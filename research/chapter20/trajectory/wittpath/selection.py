"""Choose a compact model by matching how a reference learns on training data."""
from copy import deepcopy
from dataclasses import dataclass
from operator import index

import torch


@dataclass(frozen=True)
class Selection:
    choice: str
    scores: dict
    diagnostics: dict
    horizons: tuple


def select_path(reference,candidates,*,batches,optimizer,advance,probe,
                horizons=(1,4,12),score=None,center=False):
    """Trial independent copies from a common optimizer restart.

    optimizer(copy) builds a fresh optimizer. advance(copy, opt, batch, j)
    takes a complete step with j starting at one. probe(copy) returns the
    response tensor. score(copy) optionally returns a diagnostic loss.
    Provide pre-drawn training data, deterministic CPU callbacks, and no
    external side effects. The returned choice keys the original mapping.
    """
    hops = tuple(index(i) for i in horizons)
    if (not candidates or not hops or hops[0]<1 or hops!=tuple(sorted(set(hops)))
            or len(batches)<hops[-1]):
        raise ValueError("supply candidates and positive ordered horizons within the batch stream")

    def trace(model):
        points = {}
        with torch.random.fork_rng(devices=[]):
            m = deepcopy(model)
            opt = optimizer(m)
            for j in range(hops[-1]+1):
                if j:
                    advance(m,opt,batches[j-1],j)
                if j and j not in hops:
                    continue
                with torch.no_grad():
                    z = probe(m).detach().double().clone()
                    if not z.numel() or not torch.isfinite(z).all():
                        raise ValueError("expected nonempty finite response")
                    if center:
                        if z.ndim<1 or z.size(-1)<2:
                            raise ValueError("centering requires two or more output channels")
                        z -= z.mean(-1,keepdim=True)
                    value = None if score is None else float(score(m))
                    if value is not None and not torch.isfinite(torch.tensor(value)):
                        raise ValueError("nonfinite diagnostic")
                    points[j] = z,value
        return points

    teacher = trace(reference)
    diagnostics,scores = {},{}
    for key,candidate in candidates.items():
        trial = trace(candidate)
        records = []
        for j,(target,_) in teacher.items():
            x,value = trial[j]
            if target.shape!=x.shape or x.shape!=trial[0][0].shape or target.shape!=teacher[0][0].shape:
                raise ValueError("all probe responses must have the same shape")
            row = dict(step=j,absolute=float((target-x).norm()),loss=value)
            if j:
                a = target-teacher[0][0]
                b = x-trial[0][0]
                if a.norm()==0:
                    raise ValueError("reference response did not move")
                row.update(error=float((a-b).norm()/a.norm()),ratio=float(b.norm()/a.norm()),
                           cosine=float((a*b).sum()/(a.norm()*b.norm())) if b.norm() else 0.)
            records.append(row)
        scores[key] = sum(r["error"]**2 for r in records[1:])/len(hops)
        diagnostics[key] = records
    return Selection(min(scores,key=scores.get),scores,diagnostics,hops)
