"""Budget-controlled rank changes for CPU IOProjection layers and AdamW."""
from dataclasses import dataclass
import math
from operator import index

import torch
from torch import nn
from wittalgebra.observe import IOProjection


@dataclass(frozen=True)
class RankUpdate:
    before: dict
    after: dict
    moves: tuple
    attempts: tuple
    relative_error: float
    recycled_scalars: int
    released_scalars: int = 0


def _validate(model,optimizer):
    if not isinstance(optimizer,torch.optim.AdamW):
        raise TypeError("requires torch.optim.AdamW")
    if any(m.training for m in model.modules()):
        raise ValueError("use a deterministic model in evaluation mode")
    layers = {n:m for n,m in model.named_modules() if
              isinstance(m,IOProjection) and m.down is not None}
    if not layers:
        raise ValueError("no trainable factor pairs")
    registered = [p for _,p in model.named_parameters(remove_duplicate=False)]
    optimized = [p for group in optimizer.param_groups for p in group["params"]]
    for m in layers.values():
        if m.parts!=1 or not 1<=len(m.down)<=min(m.i,m.o):
            raise ValueError("expected an unsliced low-rank projection")
        for p in (m.down,m.up):
            if (not p.requires_grad or p.device.type!="cpu" or
                    p.dtype not in (torch.float32,torch.float64) or
                    not torch.isfinite(p).all() or
                    sum(q is p for q in registered)!=1 or sum(q is p for q in optimized)!=1):
                raise ValueError("need independent trainable CPU factors owned by this optimizer")
            if p.grad is not None:
                raise ValueError("call optimizer.zero_grad(set_to_none=True) before rank edits")
            for key,x in optimizer.state.get(p,{}).items():
                if key=="step":
                    continue
                if key not in ("exp_avg","exp_avg_sq","max_exp_avg_sq") or x.shape!=p.shape:
                    raise ValueError("unsupported optimizer state")
    return layers


@torch.enable_grad()
def _stats(model,layers,loss,batches,release):
    stats = {n:(torch.zeros(0 if release else m.o,m.i,dtype=torch.double),
                torch.zeros(len(m.down),dtype=torch.double)) for n,m in layers.items()}
    captured = {}
    def hook(n):
        def save(m,args,y):
            if n in captured or len(args)!=1:
                raise ValueError("each projection needs one call with one tensor")
            captured[n] = args[0].detach(),y
        return save
    handles = []
    try:
        for n,m in layers.items():
            handles.append(m.register_forward_hook(hook(n)))
        for batch in batches:
            captured.clear()
            value = loss(model,batch)
            if value.ndim!=0 or not torch.isfinite(value) or len(captured)!=len(layers):
                raise ValueError("need a finite scalar loss visiting every selected map")
            grad = torch.autograd.grad(value,[captured[n][1] for n in layers])
            with torch.no_grad():
                for (n,m),g in zip(layers.items(),grad):
                    x = captured[n][0].reshape(-1,m.i).double()
                    g = g.reshape(-1,m.o).double()
                    G,saliency = stats[n]
                    if not release:
                        G.addmm_(g.T,x)
                    # Squared first-order deletion proxy, summed over positions.
                    saliency.add_(((x@m.down.double().T)*(g@m.up.double())).square().sum(0))
    finally:
        for h in handles:
            h.remove()
    if any(not torch.isfinite(x).all() for pair in stats.values() for x in pair):
        raise ValueError("invalid activations or gradients")
    return stats


def _svd(w):
    try:
        return torch.linalg.svd(w,full_matrices=False)
    except torch.linalg.LinAlgError:
        # LAPACK divide-and-conquer can fail on nearly repeated small values.
        from scipy.linalg import svd
        u,s,v = svd(w.numpy(),full_matrices=False,lapack_driver="gesvd")
        return torch.from_numpy(u),torch.from_numpy(s),torch.from_numpy(v)


def _span(w):
    u,s,_ = _svd(w.double())
    return u[:,s>s[0]*max(w.shape)*torch.finfo(w.dtype).eps]


def _novel(m,g,k):
    # Only the component outside both existing spans requires higher rank.
    a,b = _span(m.up),_span(m.down.T)
    z = g-a@(a.T@g)
    z = z-(z@b)@b.T
    _,s,v = _svd(z)
    usable = int((s>g.norm()*1e-10).sum())
    size = min(k,usable,min(m.i,m.o)-len(m.down))
    return s[:size],v[:size]


def _resize(p,axis,ids,extra):
    keep = p.index_select(axis,ids)
    return nn.Parameter(torch.cat((keep,extra.to(p)),dim=axis))


def _replace(optimizer,edits):
    new = {}
    positions = {}
    for key,(before,after,axis,ids) in edits.items():
        for group in optimizer.param_groups:
            for j,p in enumerate(group["params"]):
                if p is before:
                    positions[key] = group,j
        if before in optimizer.state:
            state = {}
            for name,x in optimizer.state[before].items():
                if name=="step":
                    state[name] = x
                else:
                    y = x.new_zeros(after.shape)
                    y.narrow(axis,0,len(ids)).copy_(x.index_select(axis,ids))
                    state[name] = y
            new[key] = state
    for key,(before,after,axis,ids) in edits.items():
        group,j = positions[key]
        group["params"][j] = after
        if key in new:
            del optimizer.state[before]
            optimizer.state[after] = new[key]


def _change(layers,source,target,indices,new_rows):
    edits = {}
    for name in dict.fromkeys([source,target]):
        if name is None:
            continue
        m = layers[name]
        keep = torch.ones(len(m.down),dtype=torch.bool)
        if name==source:
            keep[indices] = False
        ids = torch.where(keep)[0]
        append = new_rows if name==target else new_rows.new_empty(0,m.i)
        up = m.up.new_zeros(m.o,len(append))
        for attr,axis,extra in (("up",1,up),("down",0,append)):
            p = getattr(m,attr)
            edits[name,attr] = p,_resize(p,axis,ids,extra),axis,ids
    return edits


def _apply(layers,edits,slot):
    for (name,attr),data in edits.items():
        setattr(layers[name],attr,data[slot])


@torch.no_grad()
def redistribute_ranks_(model,optimizer,loss,batches,probe,*,max_move=4,
                        min_rank=1,max_error=.01,policy="transfer",seed=35,
                        max_gradient_bytes=256<<20):
    """Try one move per equal-cost group using observed derivative information.

    Call in eval mode after optimizer.step() and zero_grad(set_to_none=True).
    loss(model,batch) is differentiable, probe(model) returns a deterministic
    tensor used for the aggregate relative L2 guard. Calibration and probe
    must only access training data. Accepted edits replace Parameter objects
    and corresponding AdamW state in place. Discard external references.
    'local' recycles in the donor layer, 'random' chooses another recipient.
    'release' removes directions without allocating them elsewhere.
    max_gradient_bytes caps the joint float64 product-gradient payload only.
    """
    cap,minimum = index(max_move),index(min_rank)
    batches = tuple(batches)
    if (cap<1 or minimum<1 or not batches or not math.isfinite(max_error) or
            max_error<0 or policy not in ("transfer","local","random","release")):
        raise ValueError("invalid move, minimum rank, tolerance, batches or policy")
    layers = _validate(model,optimizer)
    release = policy=="release"
    gradient_bytes = 0 if release else 8*sum(m.o*m.i for m in layers.values())
    if max_gradient_bytes is not None and gradient_bytes>index(max_gradient_bytes):
        raise ValueError("dense product gradients exceed max_gradient_bytes")
    before = {n:len(m.down) for n,m in layers.items()}
    if min(before.values())<minimum:
        raise ValueError("some ranks already below minimum")
    base = probe(model).detach().double().clone()
    if not base.numel() or not torch.isfinite(base).all():
        raise ValueError("expected a finite nonempty probe output")
    norm = base.norm().clamp_min(1e-100)
    stats = _stats(model,layers,loss,batches,release)
    novel = {} if release else {n:_novel(m,stats[n][0],cap) for n,m in layers.items()}
    groups = {}
    for n,m in layers.items():
        groups.setdefault(m.o+m.i,[]).append(n)
    rng = torch.Generator().manual_seed(seed)
    edits,moves,attempts = {},[],[]
    error = 0.
    try:
        for cost,names in groups.items():
            targets = [] if release else [n for n in names if len(novel[n][0])]
            if not release and (len(names)<2 or not targets):
                continue
            best = None if release else max(targets,key=lambda n:float(novel[n][0].norm()))
            sources = [n for n in names if n!=best and before[n]>minimum]
            if not sources:
                continue
            def score(name):
                k = min(before[name]-minimum,cap)
                return float(stats[name][1].sort().values[:k].mean())
            donor = min(sources,key=score)
            target = best
            if policy=="local":
                target = donor
            if policy=="random":
                choices = [n for n in targets if n!=donor]
                target = choices[int(torch.randint(len(choices),(1,),generator=rng))]
            if release:
                dirs = layers[donor].down[:0]
                k = min(cap,before[donor]-minimum)
                scale = 1.
            else:
                dirs = novel[target][1]
                k = min(len(dirs),before[donor]-minimum)
                scale = layers[target].down.double().norm(dim=1).median().clamp_min(.01)
            while k:
                ids = stats[donor][1].argsort()[:k]
                trial = _change(layers,donor,target,ids,dirs[:k]*scale)
                _apply(layers,trial,1)
                accept = False
                try:
                    prediction = probe(model).detach().double()
                    if prediction.shape!=base.shape:
                        raise ValueError("probe output changed shape")
                    delta = float((prediction-base).norm()/norm)
                    accept = math.isfinite(delta) and delta<=max_error
                    attempts.append((donor,target,k,delta if math.isfinite(delta) else None))
                finally:
                    if not accept:
                        _apply(layers,trial,0)
                if accept:
                    error = delta
                    edits.update(trial)
                    moves.append((donor,target,k,cost))
                    break
                k //= 2
        after = {n:len(m.down) for n,m in layers.items()}
        _replace(optimizer,edits)
    except BaseException:
        _apply(layers,edits,0)
        raise
    return RankUpdate(before,after,tuple(moves),tuple(attempts),error,
                      sum(k*cost for _,q,k,cost in moves if q is not None),
                      sum(k*cost for _,q,k,cost in moves if q is None))
