"""Unknown hierarchy and heterogeneous ranks from symmetric products alone."""
from operator import index

import numpy as np
import torch
from witttree import TreeProjection,levels

from .entries import RankedTree,_choose,_cuts,_cross,_take
from .forward import _Products
from .fit import ProductReport


def _strips(mv,nodes,pivots,factors):
    # Excite one label per node per row. Remove every interaction between
    # nodes at this depth using the previously recovered coarser factors.
    n = nodes.size
    q = pivots.shape[1]
    labels = nodes.ravel()
    x = np.zeros((q,n))
    x[np.arange(q),np.take_along_axis(nodes,pivots,axis=1)] = 1.
    y = mv(x)[:,labels].copy()
    x = x[:,labels]
    for h,u in factors.items():
        v = u[labels].reshape(h,n//h,-1)
        signal = np.einsum("bhi,hir->hbr",x.reshape(q,h,-1),v)
        y -= np.einsum("hbr,hir->bhi",signal[np.arange(h)^1],v).reshape(q,n)
    return y.reshape(q,len(nodes),-1).transpose(1,0,2)


def _decode(y,pivots,a,b,tol):
    # Symmetry makes sampled columns serve as sampled rows too.
    left = np.take_along_axis(pivots,a,axis=1)
    right = np.take_along_axis(pivots,b,axis=1)
    rows = _take(y,a)
    cols = _take(y,b).transpose(0,2,1)
    out,inp,da,db,rank = _cross(rows,cols,_take(cols,left),tol)
    mask = da<db
    ok = (mask.sum(1)==y.shape[2]//2) & (rank>0) & (rank<a.shape[1])
    ok &= np.take_along_axis(mask,left,1).all(1)
    ok &= ~np.take_along_axis(mask,right,1).any(1)
    # Validate the proposed split on all probed off-diagonal entries.
    u = np.where(mask[:,:,None],out,inp)
    across = mask[:,None,:]!=np.take_along_axis(mask,pivots,axis=1)[:,:,None]
    err = np.where(across,y-_take(u,pivots)@u.transpose(0,2,1),0.)
    scale = np.linalg.norm(np.where(across,y,0.),axis=(1,2))
    ok &= np.linalg.norm(err,axis=(1,2))<=50*tol*scale
    return ok,mask,u[:,:,:-1],rank


class _NoSplit(ValueError):
    pass


def _find(y,pivots,nodes,k,cuts,tol,rng,trials):
    p,q,size = y.shape
    factors = np.empty((nodes.size,k-1))
    ranks = np.zeros(p,dtype=np.int64)
    next_nodes = np.empty_like(nodes)
    # Limit the number of candidate minors resident at once.
    block = max(1,min(2**18//(len(cuts[0])*k*k),2**20//(size*q)))
    for start in range(0,p,block):
        pending = np.arange(start,min(start+block,p))
        for _ in range(trials):
            if not len(pending):
                break
            subset = np.argpartition(rng.random((len(pending),q)),2*k-1,axis=1)[:,:2*k]
            local = np.take_along_axis(pivots[pending],subset,axis=1)
            panel = np.take_along_axis(_take(y[pending],subset),local[:,None,:],axis=2)
            choice = _choose(panel,cuts,tol)
            take = choice>=0
            if not take.any():
                continue
            ids = pending[take]
            a,b = (np.take_along_axis(subset[take],cut[choice[take]],axis=1) for cut in cuts)
            ok,mask,u,r = _decode(y[ids],pivots[ids],a,b,tol)
            chosen = ids[ok]
            factors[nodes[chosen]] = u[ok]
            ranks[chosen] = r[ok]
            order = np.argsort(~mask[ok],axis=1,kind="stable")
            next_nodes[chosen] = np.take_along_axis(nodes[chosen],order,1)
            pending = pending[~np.isin(pending,chosen)]
        if len(pending):
            raise _NoSplit(f"unresolved symmetric split at node width {size}")
    return next_nodes,factors[:,:ranks.max()].copy(),np.repeat(ranks,2)

@torch.no_grad()
def blind_symmetric(apply,width,*,leaf=8,max_rank=4,seed=35,trials=96,rtol=1e-7,
                    checks=5,tolerance=1e-5,dtype=torch.float32):
    """Recover a shuffled symmetric operator from Ax, given leaf size and rank cap.

    Uses internal sampled strips, no entry or transpose callback. Infers
    individual sibling ranks. Returns a trainable RankedTree and a probe
    report, and raises ValueError on ambiguous or unvalidated structure.
    """
    n,b,r,t,checks = map(index,(width,leaf,max_rank,trials,checks))
    if (b<2 or n%b or not 1<=r<min(b,9) or t<1 or not 0<rtol<1
            or checks<1 or not 0<tolerance<1 or dtype not in (torch.float32,torch.float64)):
        raise ValueError("invalid leaf, hidden rank cap, trials, tolerance or precision")
    hs = levels(n//b)
    mv = _Products(apply,n)
    k = r+1
    cuts = _cuts(k)
    rng = np.random.default_rng(seed)
    order = np.arange(n)
    factors,ranks = {},{}
    for h in hs:
        nodes = order.reshape(h//2,-1)
        q = min(nodes.shape[1],4*k+8)
        for attempt in range(3):
            positions = np.argpartition(rng.random(nodes.shape),q-1,axis=1)[:,:q]
            y = _strips(mv,nodes,positions,factors)
            try:
                nodes,factors[h],ranks[h] = _find(y,positions,nodes,k,cuts,rtol,rng,t)
                break
            except _NoSplit:
                if attempt==2:
                    raise
        order = nodes.ravel()
    discovery = mv.count
    leaves = order.reshape(n//b,b)
    pivots = np.broadcast_to(np.arange(b),leaves.shape)
    blocks = _strips(mv,leaves,pivots,factors)
    with torch.random.fork_rng(devices=[]):
        p = TreeProjection(n,n,n//b,{h:int(rr.max()) for h,rr in ranks.items()}).to(dtype)
    p.blocks[:,0].copy_(torch.from_numpy(blocks.transpose(0,2,1)))
    for h,u in factors.items():
        e = p.edges[str(h)]
        f = torch.from_numpy(u[order]).reshape(h,n//h,-1)
        e.up[:,0].copy_(f)
        e.down.copy_(f.transpose(1,2))
    model = RankedTree(p,order,ranks,0,{})
    x = rng.normal(size=(checks,n))
    expected = mv(x)
    actual = model(torch.from_numpy(x).to(dtype)).double().numpy()
    err = np.linalg.norm(expected-actual,axis=1)/np.maximum(np.linalg.norm(expected,axis=1),1e-300)
    if not np.isfinite(err).all() or max(err)>tolerance:
        raise ValueError("symmetric model failed held-out validation")
    report = ProductReport("blind_symmetric",discovery,b,0,checks,tuple(err.tolist()))
    return model,report
