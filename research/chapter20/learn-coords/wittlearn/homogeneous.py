"""Positive coordinate changes for pairs separated by a homogeneous activation."""
from dataclasses import dataclass
import math

import torch
from torch import nn


@dataclass(frozen=True)
class CoordinateChange:
    """Scales are in the same order as the named pairs."""
    pairs: tuple
    scales: tuple
    objective: str
    degree: float
    bound: float
    before: float
    after: float
    batches: int


def _pairs(model,pairs):
    params = {id(p) for p in model.parameters()}
    named = []
    for first,last in pairs:
        a,b = model.get_submodule(first),model.get_submodule(last)
        if not (isinstance(a,nn.Linear) and isinstance(b,nn.Linear)
                and a.out_features==b.in_features and a.out_features>0
                and a.bias is None and b.bias is None):
            raise ValueError("expected pairs of compatible bias-free linear layers")
        for w in (a.weight,b.weight):
            if (id(w) not in params or w.device.type!="cpu"
                    or w.dtype not in (torch.float32,torch.float64)
                    or not torch.isfinite(w).all()):
                raise ValueError("expected distinct finite CPU float32 or float64 weights")
            params.remove(id(w))
            named.append(w)
    if not named:
        raise ValueError("expected at least one pair")
    return named


def _stats(model,weights,calibration,loss,align):
    # Each gradient row here averages over one user-supplied batch.
    if loss is None or calibration is None:
        raise ValueError("provide calibration batches and a scalar loss(model, batch)")
    if not all(w.requires_grad for w in weights):
        raise ValueError("calibration needs differentiable weights")
    gsum = [torch.zeros_like(w,dtype=torch.float64) for w in weights]
    stats = [torch.zeros(w.size(i%2),dtype=torch.float64) for i,w in enumerate(weights)]
    cache = []
    count = 0
    with torch.enable_grad():
        for batch in calibration:
            value = loss(model,batch)
            if value.ndim or not torch.isfinite(value):
                raise ValueError("expected one finite scalar loss")
            grads = torch.autograd.grad(value,weights)
            for i,g in enumerate(grads):
                if not torch.isfinite(g).all():
                    raise ValueError("nonfinite gradient")
                if align:
                    gsum[i].add_(g)
                else:
                    stats[i].add_(g.double().square().sum(1-i%2))
            if align:
                cache.append(grads)
            count += 1
    if count < (2 if align else 1):
        raise ValueError("alignment needs two or more batches, sensitivity at least one")
    if align:
        for grads in cache:
            for i,g in enumerate(grads):
                # Predict the improvement on this batch from a normalized
                # first update using all the other calibration batches.
                stats[i].add_(((gsum[i]-g).sign()*g).sum(1-i%2))
    return [z/count for z in stats],count


def _choose(left,right,p,bound,objective):
    if objective=="alignment":
        # Maximize left / t + right * t**p over a bounded positive interval.
        # The only possible interior maximum has both coefficients negative.
        interior = (left<0)&(right<0)
        root = torch.ones_like(left)
        root[interior] = (left[interior]/(p*right[interior])).pow(1/(1+p))
        one = torch.ones_like(left)
        cand = torch.stack((one,one/bound,one*bound,root.clamp(1/bound,bound)))
        scores = left/cand+right*cand.pow(p)
        t = cand.gather(0,scores.argmax(0,keepdim=True)).squeeze(0)
        return t,left+right,scores.amax(0)
    # Keep both factors unchanged if either measured energy vanishes.
    good = (left>0)&(right>0)
    t = torch.ones_like(left)
    if objective=="weights":
        t[good] = (p*right[good]/left[good]).pow(1/(2+2*p))
        t.clamp_(1/bound,bound)
        score = left*t.square()+right*t.pow(-2*p)
    else:
        t[good] = (left[good]/(p*right[good])).pow(1/(2+2*p))
        t.clamp_(1/bound,bound)
        score = left/t.square()+right*t.pow(2*p)
    return t,left+right,score

@torch.no_grad()
def reparameterize_mlp_(model,pairs,*,degree,objective="weights",bound=math.sqrt(2),
                        calibration=None,loss=None):
    """Choose per-hidden-unit scales for bias-free B f(A x), then apply in place.

    Caller guarantees f(t*x) = t**degree*f(x) coordinatewise for t>0,
    no shared use of A or B, and a deterministic scalar loss(model, batch)
    for data-driven policies. Requires an eval-mode CPU model. Run before
    initializing an optimizer. Existing optimizer state is not transformed.

    weights minimizes paired squared norms. sensitivity minimizes average
    squared batch-gradient norm over these weights. alignment maximizes a
    first-order estimate of cross-batch progress for a sign step with leave-
    one-out gradients. Alignment caches gradients for every calibration batch.
    All moves are bounded by 1/bound <= t <= bound. Returns diagnostics.
    """
    if (not math.isfinite(degree) or degree<=0 or not math.isfinite(bound)
            or bound<1 or degree*math.log(bound)>300):
        raise ValueError("expected a positive degree and a finite safe scale bound >= 1")
    if objective not in ("weights","sensitivity","alignment"):
        raise ValueError("unknown objective")
    if any(m.training for m in model.modules()):
        raise ValueError("call eval() before choosing coordinates")
    pairs = tuple(tuple(pair) for pair in pairs)
    weights = _pairs(model,pairs)
    if objective=="weights":
        stats = [w.double().square().sum(1-i%2) for i,w in enumerate(weights)]
        count = 0
    else:
        stats,count = _stats(model,weights,calibration,loss,objective=="alignment")
    before = after = 0.
    scales,updates = [],[]
    for i in range(0,len(weights),2):
        t,base,score = _choose(stats[i],stats[i+1],degree,bound,objective)
        before += base.sum().item()
        after += score.sum().item()
        a,b = weights[i:i+2]
        updates.extend(((a.double()*t[:,None]).to(a),
                        (b.double()/t.pow(degree)).to(b)))
        scales.append(t)
    if not (math.isfinite(before) and math.isfinite(after) and
            all(torch.isfinite(x).all() for x in updates)):
        raise ValueError("coordinate change outside available precision")
    for w,new in zip(weights,updates):
        w.copy_(new)
    return CoordinateChange(pairs,tuple(scales),objective,degree,bound,before,after,count)
