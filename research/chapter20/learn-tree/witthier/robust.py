"""Noisy order discovery with eight-pivot rank tests and held-back probes."""
from itertools import combinations
from operator import index

import numpy as np
import torch
from witttree import TreeProjection

from .sketch import OrderedTree, _get, _shape, _permutation


def _partitions(p=8):
    # Up to swapping the two children, enumerate every nondegenerate split.
    result = []
    for k in range(2,p//2+1):
        a = np.array([t for t in combinations(range(p),k) if k<p//2 or t[0]==0])
        b = np.array([np.setdiff1d(np.arange(p),t) for t in a])
        result.append((a,b))
    return result


_PARTS = _partitions()


def _candidates(w):
    # Infer which of these eight probes belong together by looking for two
    # rank-one cross interactions on their 8 by 8 observed submatrix.
    scores,pairs = [],[]
    for a,b in _PARTS:
        z = np.stack([w[a[:,:,None],b[:,None,:]],w[b[:,None,:],a[:,:,None]]])
        s = np.linalg.svd(z,compute_uv=False)
        scores.extend((s[:,:,1:]**2).sum((0,2))/((a.shape[1]-1)*(b.shape[1]-1)))
        pairs.extend(zip(a,b))
    return [pairs[i] for i in np.argsort(scores)[:2]]


def _errors(views,probes,other):
    # Each other-side coordinate is summarized by one scalar per direction.
    v = views[:,probes]
    cross = v[:,:,other]
    direction = np.linalg.svd(cross,full_matrices=False)[0][:,:,:1]
    residual = v-direction@(direction.transpose(0,2,1)@v)
    return (residual**2).sum((0,1))/(len(probes)-1)


def _split(v):
    n = v.shape[-1]
    m = n//2
    ids = np.arange(n)
    best = np.inf
    for panel in (ids[:8],ids[8:16],np.r_[ids[:4],ids[8:12]]):
        w = v[0,panel[:,None],panel]
        for a,b in _candidates(w):
            a,b = panel[a],panel[b]
            delta = _errors(v,b,a)-_errors(v,a,b)
            delta[a],delta[b] = -np.inf,np.inf
            side = np.argpartition(delta,m)[:m]
            mask = np.zeros(n,dtype=bool)
            mask[side] = True
            left,right = ids[mask],ids[~mask]
            # Score the inferred partition against *both* sets of probes.
            # The number of residual degrees is constant for balanced halves.
            cost = 0.
            for child,other in ((left,right),(right,left)):
                cross = v[:,child[child<v.shape[1]]][:,:,other]
                cost += (np.linalg.svd(cross,compute_uv=False)[:,1:]**2).sum()
            if cost<best:
                best = cost
                order = np.r_[left,right]
    return order


def discover_noisy(entries,width,leaf=8,*,seed=0):
    """Infer joint order for equal-size binary children with noisy rank-one links.

    Use sixteen rows and columns per node, including two disjoint sets
    of eight pivot positions sampled without replacement. Always proposes
    an order. Check held-out rows or products before relying on it.
    """
    n,leaf,hs = _shape(width,leaf)
    if leaf<8:
        raise ValueError("noisy splitting requires leaf width >= 8")
    rng = np.random.default_rng(seed)
    order = np.arange(n)
    for h in hs:
        for node in order.reshape(h//2,-1):
            rng.shuffle(node)
            pivots = node[:16,None]
            v = np.stack([_get(entries,pivots,node),_get(entries,node,pivots)])
            node[:] = node[_split(v)]
    return order


@torch.no_grad()
def fit_noisy(entries,width,leaf=8,*,order=None,seed=0,samples=4,dtype=torch.float32):
    """Fit a noisy tree with multiple sampled rows and columns per sibling block."""
    n,leaf,hs = _shape(width,leaf)
    samples = index(samples)
    if not 1<=samples<=leaf or dtype not in (torch.float32,torch.float64):
        raise ValueError("use 1..leaf samples and float32 or float64")
    if order is None:
        order = discover_noisy(entries,n,leaf,seed=seed)
    order = _permutation(order,n)
    with torch.random.fork_rng(devices=[]):
        model = TreeProjection(n,n,n//leaf,{h:1 for h in hs}).to(dtype=dtype)
    ids = order.reshape(-1,leaf)
    model.blocks[:,0].copy_(torch.from_numpy(_get(entries,ids[:,:,None],ids[:,None,:])))
    for h in hs:
        targets = order.reshape(h,-1)
        sources = targets[np.arange(h)^1]
        # Favor high-energy columns, then rows, for a better-conditioned
        # small intersection. The pilot costs two rows per rectangle.
        pilot = _get(entries,targets[:,:2,None],sources[:,None,:])
        ci = np.argsort(-(pilot**2).sum(1),axis=1)[:,:samples]
        chosen = np.take_along_axis(sources,ci,axis=1)
        cols = _get(entries,targets[:,:,None],chosen[:,None,:])
        ri = np.argsort(-(cols**2).sum(2),axis=1)[:,:samples]
        chosen = np.take_along_axis(targets,ri,axis=1)
        rows = _get(entries,chosen[:,:,None],sources[:,None,:])
        u = np.linalg.svd(cols,full_matrices=False)[0][:,:,0]
        v = np.linalg.svd(rows,full_matrices=False)[2][:,0,:]
        # Least squares amplitude, counting the small intersection twice.
        ur = np.take_along_axis(u,ri,axis=1)
        vc = np.take_along_axis(v,ci,axis=1)
        num = (ur*(rows@v[:,:,None])[:,:,0]).sum(1)
        num += ((u[:,None,:]@cols)[:,0,:]*vc).sum(1)
        den = (ur**2+vc**2).sum(1)
        scale = np.divide(num,den,out=np.zeros_like(num),where=den>0)
        edge = model.edges[str(h)]
        edge.up.view(h,-1).copy_(torch.from_numpy(u*scale[:,None]))
        edge.down.view(h,-1).copy_(torch.from_numpy(v[np.arange(h)^1]))
    return OrderedTree(model,order)
