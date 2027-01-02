"""Transfer a dense model to a trainable projection budget at a training boundary."""
import copy
from dataclasses import dataclass
from operator import index
from time import perf_counter

import torch
from torch.nn import functional as F
from wittalgebra.observe import capture_io, sensitivity_costs, allocate_ranks, project_layers


@dataclass(frozen=True)
class Intervention:
    """Calibration and selection counts exclude any later training or validation."""
    ranks: dict
    method: str
    calibration_batches: int
    fit_seconds: float
    search_seconds: float
    search_forwards: int
    reverse_products: int
    selected_parameters: int


def _score(model,probe,select):
    z = select(model(probe))
    if z.ndim<2 or z.size(-1)<2 or not torch.isfinite(z).all():
        raise ValueError("expected finite logits on the final axis")
    return z.reshape(-1,z.size(-1))


def fit_projections(model,names,batches,probe,budget,*,select=lambda y:y,
                    method="kl",rank_step=8,probes=4,seed=35):
    """Return an independent compact model and Intervention.

    CPU float32, deterministic eval-mode model. Supply simple projection module
    names, each used once per forward. A batch is passed directly to model().
    select(output) returns the logits to preserve. No target labels required.
    budget counts parameters in replacements including learned biases. Build
    a fresh optimizer for the returned model. Use method='fisher' to avoid
    one full-model trial per candidate at the cost of a local approximation.
    """
    rank_step,probes,budget = map(index,(rank_step,probes,budget))
    if min(rank_step,probes,budget)<1 or method not in ("kl","energy","fisher"):
        raise ValueError("invalid selection options")
    names = tuple(names)
    if not names or any(not n or any(n.startswith(k+".") for k in names) for n in names):
        raise ValueError("select nonempty, disjoint projection paths")
    if any(m.training for m in model.modules()):
        raise ValueError("call eval() before fitting")
    layers = {n:model.get_submodule(n) for n in names}
    if len({id(m) for m in layers.values()})!=len(names):
        raise ValueError("expected distinct modules")
    start = perf_counter()
    count = 0
    with torch.no_grad(), capture_io(layers) as moments:
        for x in batches:
            model(x)
            count += 1
    if set(moments)!={(n,0,None) for n in names}:
        raise ValueError("expected unsliced calls to every selected layer")
    paths = {k:io.fit() for k,io in moments.items()}
    fit = perf_counter()-start
    choices = {}
    for key,path in paths.items():
        d = len(path.gains)
        choices[key] = list(range(rank_step,d,rank_step))+[d]
    start = perf_counter()
    forwards = reverse = 0
    if method=="kl":
        with torch.no_grad():
            base = _score(model,probe,select).log_softmax(-1)
            def objective():
                logp = _score(model,probe,select).log_softmax(-1)
                return F.kl_div(logp,base,reduction="batchmean",log_target=True)
            costs = sensitivity_costs(layers,paths,objective,ranks=choices)
        forwards = 1+sum(map(len,choices.values()))
    elif method=="energy":
        costs = {k:{r:float(p.energy-p.gains[:r].sum()) for r in choices[k]}
                 for k,p in paths.items()}
    else:
        costs = _fisher(model,layers,paths,probe,select,choices,probes,seed)
        forwards,reverse = 1,probes
    ranks = allocate_ranks(paths,budget,losses=costs)
    replacements = project_layers(paths,ranks)
    params = sum(p.numel() for m in replacements.values() for p in m.parameters())
    if params>budget:
        raise RuntimeError("allocation exceeded the projection budget")
    # Replace named modules as the shell is copied. Their old weights and any
    # stale optimizer references never enter the student.
    student = copy.deepcopy(model,{id(layers[n]):m for n,m in replacements.items()}).eval()
    record = Intervention({k[0]:r for k,r in ranks.items()},method,count,fit,
                          perf_counter()-start,forwards,reverse,params)
    return student,record


@torch.enable_grad()
def _fisher(model,layers,paths,probe,select,choices,probes,seed):
    """Estimate local effects of all rank cuts with shared reverse products.

    The categorical score has mean zero and covariance diag(p)-pp^T.
    Squaring gradient-residual inner products before summing input rows
    neglects interactions between locations and changes far from the teacher.
    """
    captured = {}
    handles = []
    def hook(name):
        def observe(module,args,kwargs,y):
            if name in captured:
                raise ValueError("Fisher estimation requires one call per projection")
            x = args[0] if args else kwargs.get("input",kwargs.get("x"))
            if not y.requires_grad:
                y = y.detach().requires_grad_()
            captured[name] = x.detach(),y
            return y
        return observe
    try:
        for name,m in layers.items():
            handles.append(m.register_forward_hook(hook(name),with_kwargs=True))
        z = _score(model,probe,select)
    finally:
        for h in handles:
            h.remove()
    if set(captured)!=set(layers):
        raise ValueError("probe must visit every selected projection")
    rng = torch.Generator().manual_seed(seed)
    probability = z.detach().softmax(-1)
    outputs = tuple(captured[k[0]][1] for k in paths)
    costs = {}
    cache = {}
    for key,path in paths.items():
        x,y = captured[key[0]]
        x = x.reshape(-1,len(path.mx)).double()-path.mx
        y = y.detach().reshape(-1,len(path.my)).double()-path.my
        cache[key] = x@path.down.T,y
        costs[key] = torch.zeros(len(path.gains),dtype=torch.double)
    for i in range(probes):
        draw = torch.multinomial(probability,1,generator=rng)
        score = -probability
        score.scatter_add_(1,draw,torch.ones_like(draw,dtype=score.dtype))
        grads = torch.autograd.grad(z,outputs,grad_outputs=score,retain_graph=i+1<probes)
        for (key,path),grad in zip(paths.items(),grads):
            coeff,target = cache[key]
            g = grad.reshape(-1,len(path.my)).double()
            base = (g*target).sum(1,keepdim=True)
            fitted = ((g@path.up)*coeff).cumsum(1)
            costs[key] += (base-fitted).square().sum(0)
    return {k:{r:float(costs[k][r-1])/(2*probes*len(z)) for r in choices[k]} for k in paths}


@torch.no_grad()
def rebalance_projections_(model):
    """Equalize L2 norms within every pair of fitted factors, in place.

    Use immediately before creating a fresh optimizer. The represented map,
    bias and parameter count are unchanged in exact arithmetic. The step
    geometry of AdamW is not invariant under this reparameterization.
    Skip components where either side is zero. Returns the model.
    """
    from wittalgebra.observe import IOProjection

    for m in model.modules():
        if isinstance(m,IOProjection) and m.down is not None:
            u,v = m.up,m.down
            a,b = u.double().norm(dim=0),v.double().norm(dim=1)
            if not (torch.isfinite(a).all() and torch.isfinite(b).all()):
                raise ValueError("expected finite trained factors")
            scale = torch.where((a>0)&(b>0),(a/b).sqrt(),1.)
            left = (u.double()/scale).to(u)
            right = (v.double()*scale[:,None]).to(v)
            if not (torch.isfinite(left).all() and torch.isfinite(right).all()):
                raise ValueError("balanced factors are outside the chosen precision")
            u.copy_(left)
            v.copy_(right)
    return model
