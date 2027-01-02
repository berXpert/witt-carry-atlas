"""Balanced mixed-rank discovery from noisy entry strips."""
from operator import index
from functools import lru_cache
from itertools import combinations
import numpy as np
import torch
from witttree import TreeProjection,levels
from wittprobe.entries import RankedTree,_Reader


def _rank(s,a,b,cap,sigma):
    return int(np.clip((s>sigma*(np.sqrt(a)+np.sqrt(b)+1.)).sum(),1,cap))


@lru_cache(None)
def _cuts(k):
    a = np.array([(0,*t) for t in combinations(range(1,2*k),k-1)])
    b = np.asarray([sorted(set(range(2*k))-set(row)) for row in a])
    return a,b


def _tails(s,cap,sigma):
    k = np.arange(len(s[0])+1)
    penalty = sigma**2*k*(2*len(s[0])-k)*2
    tail = np.cumsum(s[:,::-1]**2,axis=1)[:,::-1]
    return (tail[:,:cap+1]+penalty[:cap+1]).min(1)


def _candidates(y,pivots,cap,sigma):
    k = len(pivots)//2
    a,b = _cuts(k)
    sub = y[0,pivots[:,None],pivots]
    score = 0
    for lhs,rhs in [(a,b),(b,a)]:
        blocks = sub[lhs[:,:,None],rhs[:,None,:]]
        s = np.linalg.svd(blocks,compute_uv=False)
        score = score+_tails(s,cap,sigma)
    for i in np.argsort(score)[:3]:
        yield pivots[a[i]], pivots[b[i]]


def _classify(y,anchors,opposite,cap,sigma):
    obs = y[:,anchors,:]
    cross = obs[:,:,opposite]
    u,s,_ = np.linalg.svd(cross,full_matrices=False)
    rank = np.clip((s>sigma*(np.sqrt(len(anchors))+np.sqrt(len(opposite))+1.)).sum(1),1,cap)
    span = u[:,:,:cap]*(np.arange(cap)<rank[:,None])[:,None,:]
    res = obs-span@(span.transpose(0,2,1)@obs)
    return ((res**2).sum(1)/(len(anchors)-rank)[:,None]).sum(0)


def _score(y,mask,cap,sigma):
    q = y.shape[1]
    cost = 0
    dof = 0
    leverage = np.zeros(len(mask))
    for side in (mask,~mask):
        block = y[:,side[:q]][:,:,~side]
        a,b = block.shape[1:]
        if a<=cap:
            return np.inf,None
        u,s,vt = np.linalg.svd(block,full_matrices=False)
        r = np.clip((s>sigma*(np.sqrt(a)+np.sqrt(b)+1.)).sum(1),1,cap)
        terms = (vt[:,:cap]**2)*(np.arange(cap)<r[:,None])[:,:,None]
        leverage[~side] = terms.sum((0,1))
        k = np.arange(cap+1)
        penalty = sigma**2*k*(a+b-k)*2
        tail = np.cumsum(s[:,::-1]**2,axis=1)[:,::-1]
        cost += (tail[:,:cap+1]+penalty).min(1).sum()
        dof += 2*a*b
    return cost/dof,leverage


def _split(y,cap,sigma,rng,trials,repair):
    _,q,n = y.shape
    best = np.inf
    for attempt in range(trials):
        anchors = rng.choice(q,2*(cap+2),replace=False)
        for l,r in _candidates(y,anchors,cap,sigma):
            d = _classify(y,r,l,cap,sigma)-_classify(y,l,r,cap,sigma)
            d[l],d[r] = -np.inf,np.inf
            side = np.zeros(n,dtype=bool)
            side[np.argpartition(d,n//2)[:n//2]]=True
            for stage in range(3):
                cost,lev = _score(y,side,cap,sigma)
                # A swapped pair can masquerade as extra rank. Its rows have
                # near-unit leverage on both the incoming and outgoing strips.
                if repair and lev is not None:
                    for _ in range(3):
                        a,b = np.argmax(lev*side),np.argmax(lev*~side)
                        if min(lev[a],lev[b])<1.78:
                            break
                        new = side.copy()
                        new[[a,b]]=~new[[a,b]]
                        c,l2 = _score(y,new,cap,sigma)
                        if c>=cost:
                            break
                        cost,lev,side = c,l2,new
                if cost<best:
                    best = cost
                    result = side.copy()
                if cost<sigma**2*2 and q==n:
                    return side,attempt+1,cost
                if np.isinf(cost):
                    break
                a,b = np.flatnonzero(side[:q]),np.flatnonzero(~side[:q])
                d = _classify(y,b,np.flatnonzero(side),cap,sigma)-_classify(y,a,np.flatnonzero(~side),cap,sigma)
                new = np.zeros(n,dtype=bool)
                new[np.argpartition(d,n//2)[:n//2]]=True
                if np.array_equal(new,side):
                    break
                side = new
            if best<sigma**2*2:
                return result,attempt+1,best
    raise ValueError(f"no supported noisy split at width {n} after {trials} panels")

def _pilot(y,cap,rng):
    # Estimate the noise from a fit to the root strips. A correct cap-rank
    # split leaves roughly (a-cap)*(b-cap) independent noise directions.
    q = y.shape[1]
    rms = np.sqrt(np.mean(y**2))
    if not np.isfinite(rms) or rms<=0:
        raise ValueError("empty root signal")
    for ratio in (.02,.12,.3):
        try:
            mask,_,_ = _split(y,cap,rms*ratio,rng,6,True)
        except ValueError:
            continue
        energy = dof = 0.
        for side in (mask,~mask):
            obs = y[:,side[:q]][:,:,~side]
            _,a,b = obs.shape
            s = np.linalg.svd(obs,compute_uv=False)
            energy += (s[:,cap:]**2).sum()
            dof += 2*(a-cap)*(b-cap)
        estimate = np.sqrt(energy/dof)
        if 1e-12*rms<estimate<.25*rms:
            return float(estimate)
    raise ValueError("supply an absolute sigma for these observations")

def _cross(rows,cols,ri,ci,cap,sigma):
    # Separate estimates of column and row spaces from the two long strips.
    n = rows.shape[1]
    if len(ri)==n:
        u,s,v = np.linalg.svd(rows,full_matrices=False)
        r = _rank(s,n,n,cap,sigma)
        scale = np.sqrt(s[:r])
        return u[:,:r]*scale,v[:r].T*scale
    u,sl,_ = np.linalg.svd(cols,full_matrices=False)
    _,sr,vt = np.linalg.svd(rows,full_matrices=False)
    r = min(_rank(sl,n,len(ci),cap,sigma),_rank(sr,n,len(ri),cap,sigma))
    u,v = u[:,:r],vt[:r].T
    a,b = u[ri],v[ci]
    # For U M V.T, fit M by least squares to both sampled strips.
    # In the two Gram eigenbases the Sylvester equation is diagonal.
    l,p = np.linalg.eigh(a.T@a)
    t,q = np.linalg.eigh(b.T@b)
    rhs = a.T@(rows@v)+(u.T@cols)@b
    denom = l[:,None]+t
    if denom.min()<=1e-12:
        raise ValueError("unidentifiable amplitudes from these samples")
    core = p@((p.T@rhs@q)/denom)@q.T
    left,s,right = np.linalg.svd(core,full_matrices=False)
    return (u@left)*np.sqrt(s),(v@right.T)*np.sqrt(s)


def _strips(read,ids,previous,q):
    # y[0] contains sampled rows, y[1] sampled columns transposed. The
    # parent already observed some of both. Each scalar is read at most once.
    n = len(ids)
    y = np.empty((2,q,n))
    old = previous.shape[1] if previous is not None else 0
    if old:
        y[:,:old] = previous
    if q>old:
        new = ids[old:q,None]
        y[0,old:q,old:] = read(new,ids[old:])
        if q<n:
            y[1,old:q,q:] = read(ids[q:],new)
        y[0,old:q,:old] = y[1,:old,old:q].T
        y[1,old:q,:q] = y[0,:q,old:q].T
    return y


@torch.no_grad()
def fit_noisy_ranked(entries,width,leaf=8,*,sigma=None,max_rank=4,probes=48,
                     trials=16,seed=35,dtype=torch.float32,repair=True):
    """Infer a shared hidden tree from noisy selected entries, ranks 1..4.

    sigma is a positive absolute per-entry noise standard deviation in
    matrix units. Omit it for a pilot estimate from root strips. The
    resulting model exposes .noise_sigma. entries(i,j) must return consistent values on broadcast
    NumPy index arrays. Assume generic factors and common leaf width.
    A split can fail or be wrong. Always check on fresh entries or products.
    Returns a trainable wittprobe.RankedTree. Use .compact() to remove padding.
    """
    n,b,r,q,t = map(index,(width,leaf,max_rank,probes,trials))
    if (b<2 or n%b or not 1<=r<=4 or b<r+2 or q<2*(r+2) or t<1
            or (sigma is not None and (not np.isfinite(sigma) or sigma<=0))
            or dtype not in (torch.float32,torch.float64)):
        raise ValueError("invalid leaf size, rank, probes, trials, noise or dtype")
    hs = levels(n//b)
    read = _Reader(entries)
    rng = np.random.default_rng(seed)
    order = rng.permutation(n)
    ranks = {h:np.zeros(h,dtype=np.int64) for h in hs}
    attempts = {h:np.zeros(h//2,dtype=np.int64) for h in hs}
    with torch.random.fork_rng(devices=[]):
        p = TreeProjection(n,n,n//b,{h:r for h in hs}).to(dtype)
    for e in p.edges.values():
        e.down.zero_()

    def visit(ids,h,j,old):
        nonlocal sigma
        size = len(ids)
        y = _strips(read,ids,old,min(size,q))
        if size==b:
            # A large leaf may still have unsampled entries.
            if q<size:
                y = _strips(read,ids,y,size)
            p.blocks[j,0].copy_(torch.from_numpy(y[0]))
            return
        if sigma is None:
            sigma = _pilot(y,r,np.random.default_rng(index(seed)+1))
        mask,attempts[h][j],_ = _split(y,r,sigma,rng,t,repair)
        count = y.shape[1]
        mid = size//2
        edge = p.edges[str(h)]
        originals = ids.copy()
        for k,side in enumerate((mask,~mask)):
            a,bidx = side[:count],~side[:count]
            rows = y[0,a][:,~side]
            cols = y[1,bidx][:,side].T
            u,v = _cross(rows,cols,np.arange(a.sum()),np.arange(bidx.sum()),r,sigma)
            dest = 2*j+k
            rank = u.shape[1]
            ranks[h][dest] = rank
            edge.up[dest,0,:,:rank].copy_(torch.from_numpy(u))
            edge.down[dest^1,:rank].copy_(torch.from_numpy(v.T))
        for k,side in enumerate((mask,~mask)):
            child = ids[k*mid:(k+1)*mid]
            child[:] = originals[side]
            before = child.copy()
            visit(child,2*h,2*j+k,y[:,side[:count]][:,:,side])
            # Descendant splits permuted this child. Reorder its factors too.
            perm = np.argsort(before)
            idx = torch.from_numpy(perm[np.searchsorted(before[perm],child)])
            dest = 2*j+k
            edge.up[dest,0].copy_(edge.up[dest,0].index_select(0,idx))
            edge.down[dest].copy_(edge.down[dest].index_select(1,idx))

    visit(order,2,0,None)
    result = RankedTree(p,order,ranks,read.count,attempts)
    result.noise_sigma = float(sigma)
    return result
