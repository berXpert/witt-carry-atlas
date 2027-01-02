"""Balanced row/column discovery and exact sibling search on small sets of leaves."""
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations
from operator import index

import numpy as np
import torch

from witttree import levels


@dataclass(frozen=True)
class Hierarchy:
    """Original channel indices in tree order, shared across stacked parts."""
    rows: tuple
    cols: tuple
    groups: int

    def __post_init__(self):
        levels(self.groups)
        for order in (self.rows,self.cols):
            if (not order or len(order)%self.groups or
                    sorted(map(index,order))!=list(range(len(order)))):
                raise ValueError("orders must permute complete, equal-size leaves")

    def reorder(self,weight):
        """Map a [parts*output, input] weight to its internal coordinates."""
        i,o = len(self.cols),len(self.rows)
        if weight.ndim!=2 or weight.shape[1]!=i or weight.shape[0]%o:
            raise ValueError("incompatible weight dimensions")
        return weight.reshape(-1,o,i)[:,self.rows,:][:,:,self.cols].reshape_as(weight)

    @classmethod
    def identity(cls,i,o,groups):
        return cls(tuple(range(o)),tuple(range(i)),groups)


def _halves(score):
    # Every column scores a different partition candidate.
    out = np.full(score.shape,-1.)
    k = len(score)//2
    ids = np.argsort(-score,axis=0,kind="stable")[:k]
    np.put_along_axis(out,ids,1.,axis=0)
    return out


def _bisect(a,rng,restarts):
    # With balanced +/- signs the cross term alone determines the cut.
    z = a-a.mean(0)-a.mean(1,keepdims=True)+a.mean()
    _,_,vh = np.linalg.svd(z,full_matrices=False)
    seeds = np.column_stack((vh[:4].T,rng.normal(size=(a.shape[1],restarts))))
    c = _halves(seeds)
    for _ in range(16):
        r = _halves(z@c)
        nxt = _halves(z.T@r)
        if np.array_equal(nxt,c):
            break
        c = nxt
    r = _halves(z@c)
    best = np.argmax(((z@c)*r).sum(0))
    return r[:,best]>0,c[:,best]>0


def _leaves(a,g,rng,restarts):
    def split(rows,cols,h):
        if h==1:
            return [(rows,cols)]
        r,c = _bisect(a[np.ix_(rows,cols)],rng,restarts)
        return split(rows[r],cols[c],h//2)+split(rows[~r],cols[~c],h//2)
    return split(np.arange(a.shape[0]),np.arange(a.shape[1]),g)


def _polish(a,pairs):
    # Reassign channels between any pair of leaves without changing sizes.
    pairs = list(pairs)
    for _ in range(6):
        changed = False
        for j,k in combinations(range(len(pairs)),2):
            r,s = pairs[j]
            t,u = pairs[k]
            rows = np.concatenate((r,t))
            cols = np.concatenate((s,u))
            z = a[np.ix_(rows,cols)]
            for row_axis in (True,False):
                b = z if row_axis else z.T
                half,n = b.shape[0]//2,b.shape[1]//2
                diff = b[:,:n].sum(1)-b[:,n:].sum(1)
                order = np.argsort(-diff,kind="stable")
                if diff[order[:half]].sum() <= diff[:half].sum()+1e-13:
                    continue
                changed = True
                if row_axis:
                    rows,z = rows[order],z[order]
                else:
                    cols = cols[order]
            pairs[j] = rows[:len(r)],cols[:len(s)]
            pairs[k] = rows[len(r):],cols[len(s):]
        if not changed:
            break
    return pairs


def _trees(leaves):
    """Sibling swaps are equivalent, so force the first leaf onto the left."""
    if len(leaves)==1:
        yield leaves
        return
    for tail in combinations(leaves[1:],len(leaves)//2-1):
        left = (leaves[0],)+tail
        right = tuple(i for i in leaves if i not in left)
        for l in _trees(left):
            for r in _trees(right):
                yield l+r


def _topology(w,pairs,budget):
    g = len(pairs)
    # Singular values stay invariant under permutations inside each rectangle.
    @lru_cache(None)
    def energy(left,right):
        rows = np.concatenate([pairs[j][0] for j in left])
        cols = np.concatenate([pairs[j][1] for j in right])
        rect = w[:,rows,:][:,:,cols].reshape(-1,len(cols))
        return np.linalg.svd(rect,compute_uv=False)[:budget]**2

    def value(order):
        gains = []
        for h in levels(g):
            size = g//h
            kids = [tuple(sorted(order[j:j+size])) for j in range(0,g,size)]
            gains.append(sum(energy(kids[j],kids[j^1]) for j in range(h)))
        return sum(sorted(np.concatenate(gains),reverse=True)[:budget])
    order = max(_trees(tuple(range(g))),key=value)
    return [pairs[j] for j in order]


def _array(weight,groups,parts,budget):
    groups,parts,budget = index(groups),index(parts),index(budget)
    levels(groups)
    if (parts<=0 or budget<0 or not isinstance(weight,torch.Tensor) or
            weight.ndim!=2 or not weight.is_floating_point() or not weight.numel() or
            weight.size(0)%(parts*groups) or weight.size(1)%groups):
        raise ValueError("expected floating weight divisible into parts and child blocks")
    w = weight.detach().cpu().double().numpy().reshape(parts,-1,weight.size(1))
    if not np.isfinite(w).all():
        raise ValueError("nonfinite weight")
    return w/(np.max(np.abs(w)) or 1.)


def _plan(pairs):
    rows,cols = zip(*pairs)
    return Hierarchy(tuple(np.concatenate(rows).tolist()),tuple(np.concatenate(cols).tolist()),len(pairs))


def regroup(weight,plan,budget,*,parts=1):
    """Search all balanced binary topologies for fixed paired leaves (up to eight)."""
    if plan.groups>8:
        raise ValueError("exact topology search supports at most eight leaves")
    w = _array(weight,plan.groups,parts,budget)
    if w.shape[1:]!=(len(plan.rows),len(plan.cols)):
        raise ValueError("incompatible hierarchy and weight")
    pairs = list(zip(np.split(np.asarray(plan.rows),plan.groups),
                     np.split(np.asarray(plan.cols),plan.groups)))
    if plan.groups==2 or budget==0:
        return plan
    return _plan(_topology(w,pairs,budget))


def discover(weight,groups,budget,*,parts=1,seed=35,restarts=12,topology=True):
    """Learn matched input/output leaves, then select their sibling relationships.

    Offline dense CPU procedure. Leaf assignment is heuristic. For up to eight
    leaves search every balanced topology and optimize per-level ranks jointly.
    Above eight leaves retain the recursive split order.
    """
    w = _array(weight,groups,parts,budget)
    if index(restarts)<0:
        raise ValueError("negative restart count")
    a = np.square(w).sum(0)
    rng = np.random.default_rng(seed)
    pairs = _polish(a,_leaves(a,groups,rng,restarts))
    if topology and 2<groups<=8 and budget:
        pairs = _topology(w,pairs,budget)
    return _plan(pairs)


def topologies(plan):
    """All inequivalent balanced sibling orders for the same paired leaves."""
    if plan.groups>8:
        raise ValueError("explicit enumeration supports at most eight leaves")
    pairs = list(zip(np.split(np.asarray(plan.rows),plan.groups),
                     np.split(np.asarray(plan.cols),plan.groups)))
    for order in _trees(tuple(range(plan.groups))):
        yield _plan([pairs[i] for i in order])
