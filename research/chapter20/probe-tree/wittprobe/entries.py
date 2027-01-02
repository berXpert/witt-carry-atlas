"""Balanced shared-order discovery and rank inference from higher-order crosses."""
from itertools import combinations
from math import comb
from operator import index

import numpy as np
import torch
from witthier.sketch import OrderedTree
from witttree import TreeProjection, levels


def _labels(order, n):
    ids = np.asarray(order)
    if (ids.dtype.kind not in "iu" or ids.shape!=(n,) or
            not np.array_equal(np.sort(ids),np.arange(n))):
        raise ValueError("expected a permutation of both axes")
    return ids.astype(np.int64,copy=True)


class _Reader:
    def __init__(self,entries):
        self.entries = entries
        self.count = 0

    def __call__(self,rows,cols):
        data = np.asarray(self.entries(rows,cols))
        if data.shape!=np.broadcast_shapes(rows.shape,cols.shape) or data.dtype.kind not in "fiu":
            raise ValueError("the callback must return real entries in broadcast shape")
        self.count += data.size
        x = data.astype(np.float64,copy=False)
        if not np.isfinite(x).all():
            raise ValueError("nonfinite observations")
        return x


def _cuts(k):
    # Anchor the first label on the left to count each cut only once.
    left = np.asarray([(0,*p) for p in combinations(range(1,2*k),k-1)])
    right = np.asarray([sorted(set(range(2*k))-set(p)) for p in left])
    return left,right


def _choose(panel,cuts,tol):
    # For a correct cut, BOTH sampled sibling rectangles have rank < k.
    # First reject obvious full-rank candidates through a determinant bound.
    batch,k = len(panel),cuts[0].shape[1]
    a,b = cuts
    scale = np.max(np.abs(panel),axis=(1,2),keepdims=True)
    normalized = panel/np.where(scale>0,scale,1.)
    ab = normalized[:,a[:,:,None],b[:,None,:]]
    ba = normalized[:,b[:,:,None],a[:,None,:]]
    def possible(x):
        fro = np.linalg.norm(x,axis=(2,3))
        return np.abs(np.linalg.det(x))<=tol*fro*(fro/(k-1)**.5)**(k-1)
    batch_ids,ids = np.nonzero(possible(ab)&possible(ba))
    best = np.full(batch,-1)
    if len(ids):
        s = np.linalg.svd(np.stack([ab[batch_ids,ids],ba[batch_ids,ids]]),compute_uv=False)
        rank = (s>tol*s[...,:1]).sum(-1)
        costs = np.full((batch,len(a)),2*k+1)
        costs[batch_ids,ids] = np.where(rank.max(0)<k,rank.sum(0),2*k+1)
        valid = costs.min(1)<2*k+1
        best[valid] = costs[valid].argmin(1)
    return best


def _cross(rows,cols,small,tol):
    # W = U diag(s) V.T, C W^+ R = (C V s^-1/2) (R.T U s^-1/2).T
    u,s,vt = np.linalg.svd(small,full_matrices=False)
    keep = s>tol*s[...,:1]
    inv = keep/np.sqrt(np.where(keep,s,1.))
    a,b = u*keep[:,None,:],vt.transpose(0,2,1)*keep[:,None,:]
    out = cols@b
    inp = rows.transpose(0,2,1)@a
    # Off-subspace squared errors for each external label.
    rowerr = (cols-out@b.transpose(0,2,1))**2
    colerr = (rows.transpose(0,2,1)-inp@a.transpose(0,2,1))**2
    return (out*inv[:,None,:],inp*inv[:,None,:],rowerr.sum(-1),colerr.sum(-1),keep.sum(1))


def _take(x,ids):
    return np.take_along_axis(x,ids[:,:,None],axis=1)


def _decode(read,nodes,left,right,known,tol):
    n = nodes.shape[1]
    m = n//2
    # Ranges on the two axes share labels. Probe both directions independently.
    indices = np.concatenate((left,right),axis=1)
    anchors = np.take_along_axis(nodes,indices,axis=1)
    rows = read(anchors[:,:,None],nodes[:,None,:])
    cols = read(nodes[:,:,None],anchors[:,None,:])
    k = left.shape[1]
    ab = _cross(rows[:,:k],cols[:,:,k:],_take(cols[:,:,k:],left),tol)
    ba = _cross(rows[:,k:],cols[:,:,:k],_take(cols[:,:,:k],right),tol)
    dist_a = ab[2]+ba[3]
    dist_b = ba[2]+ab[3]
    if known:
        a = np.broadcast_to(np.arange(n)<m,dist_a.shape)
    else:
        a = dist_a < dist_b
    ok = (a.sum(1)==m) & np.take_along_axis(a,left,1).all(1)
    ok &= ~np.take_along_axis(a,right,1).any(1)
    ok &= (ab[4]<k) & (ba[4]<k)
    energy = (rows*rows).sum((1,2))+(cols*cols).sum((1,2))
    ok &= np.where(a,dist_a,dist_b).sum(1) <= (tol*10)**2*energy
    # Validate a complete pair of strips disjoint from most pivot rows/columns.
    # For nodes failing the split check, the sorted result is ignored.
    labels = np.argsort(~a,axis=1,kind="stable")
    order = np.take_along_axis(nodes,labels,axis=1)
    up = np.where(a[:,:,None],ab[0],ba[0])
    down = np.where(a[:,:,None],ba[1],ab[1])
    src = np.roll(labels,m,axis=1)
    partner = np.take_along_axis(nodes,src,axis=1)
    pred = (_take(up,labels)*_take(down,src)).sum(-1)
    ref = read(order,partner)
    ok &= np.linalg.norm(pred-ref,axis=1)<=tol*20*np.linalg.norm(ref,axis=1)
    return ok,order,up,down,np.stack((ab[4],ba[4]),axis=1)


def _level(read,nodes,k,cuts,rng,tol,trials,npdtype):
    count,n = nodes.shape
    known = cuts is None
    up = np.empty((nodes.size,k-1),dtype=npdtype)
    down = np.empty_like(up)
    ranks = np.zeros((count,2),dtype=np.int64)
    attempts = np.zeros(count,dtype=np.int64)
    # Batches bound temporary panels. All probes are vectorized over nodes.
    block = max(1,2**19//(n*k))
    if not known:
        block = min(block,max(1,2**18//(len(cuts[0])*k*k)))
    for start in range(0,count,block):
        pending = np.arange(start,min(start+block,count))
        for _ in range(trials):
            if len(pending)==0:
                break
            attempts[pending] += 1
            if known:
                r = rng.random((len(pending),2,n//2))
                piv = np.argpartition(r,k-1,axis=2)[:,:,:k]
                left,right = piv[:,0],piv[:,1]+n//2
                ids = pending
            else:
                z = rng.random((len(pending),n))
                piv = np.argpartition(z,2*k-1,axis=1)[:,:2*k]
                a = np.take_along_axis(nodes[pending],piv,axis=1)
                panel = read(a[:,:,None],a[:,None,:])
                chosen = _choose(panel,cuts,tol)
                take = chosen>=0
                if not take.any():
                    continue
                ids = pending[take]
                left,right = (np.take_along_axis(piv[take],c[chosen[take]],axis=1)
                              for c in cuts)
            ok,order,u,v,rank = _decode(read,nodes[ids],left,right,known,tol)
            accepted = ids[ok]
            previous = nodes[accepted]
            up[previous] = u[ok,:,:k-1]
            down[previous] = v[ok,:,:k-1]
            ranks[accepted] = rank[ok]
            if not known:
                nodes[accepted] = order[ok]
            pending = pending[~np.isin(pending,accepted)]
        if len(pending):
            raise ValueError(f"unresolved split(s) at width {n} after {trials} panels")
    r = int(ranks.max())
    # Later levels refine the order inside each child. Keep factors attached
    # to the original external labels until the final permutation is available.
    return up[:,:r].copy(),down[:,:r].copy(),ranks.ravel(),attempts


class RankedTree(OrderedTree):
    """Trainable tree with inferred rank metadata and exact scalar read count."""
    def __init__(self,projection,order,ranks,requests,attempts):
        super().__init__(projection,order)
        self.requests = int(requests)
        self.attempts = attempts
        self.inferred = ranks

    def compact(self):
        """Copy the fit without padding lower-rank directions to the level maximum."""
        return CompactTree(self)


class _Group(torch.nn.Module):
    def __init__(self,edge,ids,rank):
        super().__init__()
        self.h = edge.h
        self.register_buffer("ids",ids)
        self.up = torch.nn.Parameter(edge.up[ids,0,:,:rank].detach().contiguous())
        self.down = torch.nn.Parameter(edge.down[ids^1,:rank].detach().contiguous())

    def forward(self,x):
        v = x.unflatten(-1,(self.h,-1)).index_select(1,self.ids^1).transpose(0,1)
        z = torch.bmm(v,self.down.transpose(1,2))
        return torch.bmm(z,self.up.transpose(1,2)).transpose(0,1)


class CompactTree(torch.nn.Module):
    """Trainable ragged-rank copy. One batched product per distinct rank per level."""
    def __init__(self,model):
        super().__init__()
        self.register_buffer("order",model.order.clone())
        self.blocks = torch.nn.Parameter(model.projection.blocks[:,0].detach().clone())
        self.groups = torch.nn.ModuleList()
        for key,edge in model.projection.edges.items():
            rr = model.inferred[int(key)]
            for rank in np.unique(rr):
                if rank:
                    ids = torch.tensor(np.flatnonzero(rr==rank),device=edge.up.device)
                    self.groups.append(_Group(edge,ids,int(rank)))

    def forward(self,x):
        if not x.ndim or x.shape[-1]!=len(self.order):
            raise ValueError("incorrect input width")
        v = x.reshape(-1,len(self.order)).index_select(1,self.order)
        cols = v.unflatten(-1,(len(self.blocks),-1)).transpose(0,1)
        y = torch.bmm(cols,self.blocks.transpose(1,2)).transpose(0,1).contiguous().flatten(1)
        for group in self.groups:
            y.unflatten(-1,(group.h,-1)).index_add_(1,group.ids,group(v))
        return y.new_empty(y.shape).index_copy_(1,self.order,y).reshape_as(x)


@torch.no_grad()
def fit_ranked(entries,width,leaf=8,*,max_rank=4,order=None,seed=35,
               rtol=1e-6,trials=64,dtype=torch.float32):
    """Discover a hidden shared partition and ranks from selected entries.

    Supply entries(i,j) for broadcastable NumPy integer arrays, returning a
    real array of the broadcast shape. Assumes balanced recursive partitions
    with a known leaf width and generic sibling factors of rank <= max_rank.
    Directed ranks may vary. Each level is padded to its largest observed
    rank for batched execution. The optional order lists native channel IDs
    in tree order, bypassing the combinatorial split search. Validate on new
    data. Inconclusive splits raise ValueError rather than returning a model.
    """
    n,b,r,t = map(index,(width,leaf,max_rank,trials))
    if b<2 or n%b or not 0<r<b or t<1 or not 0<rtol<1:
        raise ValueError("require 0 < max_rank < leaf, whole leaves and positive tolerance/trials")
    hs = levels(n//b)
    if dtype not in (torch.float32,torch.float64):
        raise ValueError("expected float32 or float64 output")
    k = r+1
    if order is None and comb(2*k-1,k)>50000:
        raise ValueError("more than 50,000 candidate splits per panel, supply a known order")
    cuts = _cuts(k) if order is None else None
    labels = np.arange(n) if order is None else _labels(order,n)
    read = _Reader(entries)
    rng = np.random.default_rng(seed)
    factors,ranks,attempts = {},{},{}
    for h in hs:
        up,down,rr,tries = _level(read,labels.reshape(h//2,-1),k,cuts,rng,
                                  rtol,t,np.float32 if dtype==torch.float32 else np.float64)
        factors[h] = up,down
        ranks[h] = rr
        attempts[h] = tries
    with torch.random.fork_rng(devices=[]):
        p = TreeProjection(n,n,n//b,{h:int(rr.max()) for h,rr in ranks.items()}).to(dtype=dtype)
    leaves = labels.reshape(-1,b)
    p.blocks[:,0].copy_(torch.from_numpy(read(leaves[:,:,None],leaves[:,None,:])))
    for key,e in p.edges.items():
        h = int(key)
        u,v = factors.pop(h)
        e.up.copy_(torch.from_numpy(u[labels]).reshape_as(e.up))
        e.down.copy_(torch.from_numpy(v[labels]).reshape(h,n//h,-1).transpose(1,2))
    return RankedTree(p,labels,ranks,read.count,attempts)
