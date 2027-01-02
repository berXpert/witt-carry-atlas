"""Function-preserving coordinate search for fitted affine factors.

A layer represents U D + bias (in matrix notation). U R and solve(R, D)
represent the same map. Calibrate before creating a fresh optimizer.
"""
from copy import deepcopy
from dataclasses import dataclass
import math
from time import perf_counter

import torch
from wittalgebra.observe import IOProjection
from wittplan import rebalance_projections_


@dataclass(frozen=True)
class CoordinateReport:
    chosen: str
    scores: dict
    sensitivity: dict
    changes: dict
    gradients: int
    trial_steps: int
    score_batches: int
    calibration_s: float
    search_s: float


def _symmetric(x):
    return (x+x.T)*.5


def _spectral(x,power):
    e,q = torch.linalg.eigh(_symmetric(x))
    if e.min()<=0 or not torch.isfinite(e).all():
        raise ValueError("expected positive definite matrices, increase ridge")
    return (q*e.pow(power))@q.T


def _check(x):
    if (not isinstance(x,torch.Tensor) or x.ndim!=2 or x.shape[0]!=x.shape[1]
            or not x.shape[0] or x.device.type!="cpu" or
            x.dtype not in (torch.float32,torch.float64) or not torch.isfinite(x).all()
            or not torch.allclose(x,x.T,atol=1e-12,rtol=1e-6)):
        raise ValueError("expected a finite, real symmetric CPU matrix")


@torch.no_grad()
def metric_transform(a,b,*,limit=None):
    """Return the symmetric positive R minimizing tr(A M^-1 + B M), M=R R.T.

    A and B must be positive definite. A limit clips singular values
    of R to [1/limit, limit] after solving the unconstrained problem.
    Results are float64. No dense weight matrix is needed.
    """
    _check(a)
    _check(b)
    if a.shape!=b.shape or (limit is not None and (not math.isfinite(limit) or limit<1)):
        raise ValueError("expected matching shapes and limit >= 1")
    root = _spectral(b.double(),.5)
    inv = torch.linalg.inv(root)
    m = inv@_spectral(root@a.double()@root,.5)@inv
    r = _spectral(m,.5)
    if limit is not None:
        e,q = torch.linalg.eigh(r)
        r = (q*e.clamp(1/limit,limit))@q.T
    return r


def _layers(model):
    return {name:m for name,m in model.named_modules() if
            isinstance(m,IOProjection) and m.down is not None}


def _objective(loss,model,batch):
    v = loss(model,batch)
    if v.ndim!=0 or not torch.isfinite(v):
        raise ValueError("loss must return a finite scalar")
    return v


def _trace(a,b,r):
    inv = torch.linalg.inv(r)
    return float((inv@a@inv.T).trace()+(r.T@b@r).trace())


def _metrics(model,loss,batches,ridge):
    layers = _layers(model)
    weights = [p for m in layers.values() for p in (m.up,m.down)]
    grams = {}
    for name,m in layers.items():
        z = torch.zeros(len(m.down),len(m.down),dtype=torch.double)
        grams[name] = z,z.clone()
    for batch in batches:
        grads = torch.autograd.grad(_objective(loss,model,batch),weights)
        for j,(a,b) in enumerate(grams.values()):
            gu,gd = (g.double() for g in grads[2*j:2*j+2])
            a.addmm_(gu.T,gu)
            b.addmm_(gd,gd.T)
    for a,b in grams.values():
        # Use the same regularization on both terms. An unused factor stays balanced.
        scale = (a.trace()+b.trace())/(2*len(a))
        if not torch.isfinite(scale):
            raise ValueError("nonfinite factor gradients")
        for x in (a,b):
            x.diagonal().add_(ridge*float(scale) if scale>0 else 1.)
    return grams


METHODS = ("balanced","rms","diagonal","metric","axes","random")


def _transform(m,a,b,method,limit,rng):
    k = len(a)
    eye = torch.eye(k,dtype=torch.double)
    if method=="balanced":
        return eye
    if method=="rms":
        return eye*(m.up.shape[0]/m.down.shape[1])**.25
    if method=="diagonal":
        return torch.diag((a.diagonal()/b.diagonal()).pow(.25).clamp(1/limit,limit))
    if method=="random":
        return torch.linalg.qr(torch.randn(k,k,dtype=torch.double,generator=rng)).Q
    r = metric_transform(a,b,limit=limit)
    if method=="axes":
        # Conserve the metric while changing Adam's coordinate axes.
        inv = torch.linalg.inv(r)
        t = inv@a@inv.T+r.T@b@r
        r = r@torch.linalg.eigh(_symmetric(t)).eigenvectors
    return r

@torch.no_grad()
def _candidate(balanced,grams,method,limit,seed,original):
    if method=="original":
        candidate = deepcopy(original)
        candidate.zero_grad(set_to_none=True)
        total = base = 0.
        for name,m in _layers(candidate).items():
            a,b = grams[name]
            x,y = m.up.double().norm(dim=0),m.down.double().norm(dim=1)
            # The original is the inverse of equal-norm balancing.
            sq = torch.where((x>0)&(y>0),x/y,1.)
            total += float((a.diagonal()/sq+b.diagonal()*sq).sum())
            base += float(a.trace()+b.trace())
        return candidate,total/base,0.
    candidate = deepcopy(balanced)
    rng = torch.Generator().manual_seed(seed)
    total = base = 0.
    changes = []
    for name,m in _layers(candidate).items():
        a,b = grams[name]
        r = _transform(m,a,b,method,limit,rng)
        total += _trace(a,b,r)
        base += float(a.trace()+b.trace())
        u,d = m.up.double(),m.down.double()
        if method!="balanced":
            m.up.copy_(u@r)
            m.down.copy_(torch.linalg.solve(r,d))
        # Use small Gram products to check the difference without expanding U D.
        left = torch.cat((u,m.up.double()),dim=1)
        right = torch.cat((d,-m.down.double()),dim=0)
        delta = ((left.T@left)*(right@right.T)).sum().clamp_min(0.)
        denom = ((u.T@u)*(d@d.T)).sum().clamp_min(1e-300)
        diff = float((delta/denom).sqrt())
        if not math.isfinite(diff) or diff>1e-5:
            raise ValueError("coordinate change lost precision")
        changes.append(diff)
    return candidate,total/base,max(changes)


def _trial(model,loss,batches,score,lr):
    trial = deepcopy(model)
    opt = torch.optim.AdamW(trial.parameters(),lr=lr,weight_decay=.01)
    # Keep deterministic inference mode for both folds, gradients enabled.
    for batch in batches:
        opt.zero_grad(set_to_none=True)
        _objective(loss,trial,batch).backward()
        torch.nn.utils.clip_grad_norm_(trial.parameters(),1.,error_if_nonfinite=True)
        opt.step()
    with torch.no_grad():
        return [float(_objective(loss,trial,x)) for x in score]


@torch.enable_grad()
def discover_coordinates(model,loss,calibration,*,trial=(),score=(),methods=("original",*METHODS),
                         lr=.0005,limit=2.,ridge=.01,seed=35):
    """Select a coordinate system for a fresh optimizer and return a new model.

    Supply a deterministic CPU model in eval mode containing trainable,
    independent IOProjection factors. loss(model,batch) returns a scalar.
    Use three separate training-only streams. Calibration measures gradients,
    trial runs temporary AdamW updates and score measures their transfer.
    Supply just one method for direct conversion without trial and score.
    The default search includes the original weights as a control.
    Trial updates are discarded. The returned model is ready for a new optimizer.
    """
    started = perf_counter()
    methods = tuple(methods)
    if (not methods or len(set(methods))!=len(methods) or not set(methods)<=set(("original",*METHODS))
            or not 0<ridge<=1 or not 1<=limit<=1e3 or not 0<lr<math.inf):
        raise ValueError("invalid methods, ridge, limit or learning rate")
    layers = _layers(model)
    if (not layers or any(m.training for m in model.modules())
            or any(p.device.type!="cpu" or p.dtype not in (torch.float32,torch.float64)
                   for p in model.parameters())):
        raise ValueError("expected an eval-mode CPU float model with fitted factors")
    params = [p for m in layers.values() for p in (m.up,m.down)]
    selected = set(map(id,params))
    if (len(selected)!=len(params) or
            sum(id(p) in selected for _,p in model.named_parameters(remove_duplicate=False))!=len(params) or
            any(not p.requires_grad or not p.numel() for p in params)):
        raise ValueError("factor pairs must be independent, trainable and nonempty")
    calibration,trial,score = map(tuple,(calibration,trial,score))
    if not calibration or bool(score)!=bool(trial) or (len(methods)>1 and not score):
        raise ValueError("provide calibration and separate trial and scoring batches for search")
    balanced = rebalance_projections_(deepcopy(model))
    balanced.zero_grad(set_to_none=True)
    grams = _metrics(balanced,loss,calibration,ridge)
    elapsed = perf_counter()-started
    scores,sensitivity,changes = {},{},{}
    best = None
    for method in methods:
        op,sensitivity[method],changes[method] = _candidate(balanced,grams,method,limit,seed,model)
        scores[method] = _trial(op,loss,trial,score,lr) if trial else []
        value = sum(scores[method])
        if best is None or value<best[0]:
            best = (value,method,op)
    _,name,chosen = best
    report = CoordinateReport(name,scores,sensitivity,changes,len(calibration),
                              len(trial)*len(methods),len(score)*len(methods),elapsed,
                              perf_counter()-started-elapsed)
    return chosen,report
