"""Reveal an unknown binary hierarchy using only batched forward products."""
from dataclasses import dataclass
from operator import index

import numpy as np
import torch



class _Products:
    def __init__(self,apply,width):
        self.apply = apply
        self.width = width
        self.calls = self.count = 0

    def __call__(self,x):
        if x.ndim!=2 or x.shape[1]!=self.width:
            raise ValueError("expected row batches of the given width")
        z = self.apply(torch.from_numpy(np.ascontiguousarray(x)))
        if not isinstance(z,torch.Tensor) or z.shape!=x.shape or z.device.type!="cpu":
            raise ValueError("apply must return CPU tensors of the same shape")
        if z.dtype!=torch.float64:
            raise TypeError("use float64 products for hierarchy discovery")
        y = z.detach().numpy()
        if not np.isfinite(y).all():
            raise ValueError("nonfinite operator output")
        self.count += len(x)
        self.calls += 1
        return y


def _stride(depth,size):
    for b in range(1,depth):
        if size*(1<<(b-1)) >= 2*(depth-b+1)+2:
            return 1<<b
    return 1<<depth


def _local(mv,order,basis,positions):
    """Obtain local columns at every node, canceling unresolved interactions."""
    depth = len(basis)
    p = 1<<depth
    n = len(order)
    size = n//p
    q = positions.shape[1]
    nodes = order.reshape(p,size)
    stride = _stride(depth,size)
    common = depth-(stride.bit_length()-1)
    out = np.empty((p,q,size))
    for offset in range(stride):
        ids = np.arange(offset,p,stride)
        pivots = nodes[ids[:,None],positions[ids]]
        x = np.zeros((q,n))
        x[np.arange(q),pivots] = 1.
        y = mv(x)
        out[ids] = y[:,nodes[ids]].transpose(1,0,2)
        if not common:
            continue
        # On the inactive half, only its top incoming direction and the
        # shared ancestors can contribute. Estimate these coefficients,
        # then subtract ONLY the shared terms at the active node.
        half = stride//2
        start = (ids-offset+(half if offset<half else 0))*size
        pick = np.linspace(0,half*size-1,min(half*size,3*common+10),dtype=int)
        for k in range(0,len(ids),1024):
            sl = slice(k,k+1024)
            observe = start[sl,None]+pick
            mat = np.stack([u[observe] for u in basis[:common+1]],axis=-1)
            values = y[:,order[observe]].transpose(1,2,0)
            qmat,r = np.linalg.qr(mat)
            coeff = np.linalg.solve(r,qmat.swapaxes(1,2)@values)
            active = ids[sl]
            for j in range(common):
                out[active] -= coeff[:,j,:,None]*basis[j].reshape(p,1,size)[active]
        del y
    return out

def _split(y,tol):
    p,_,s = y.shape
    side = np.zeros((p,s),dtype=bool)
    done = np.zeros(p,dtype=bool)
    for a,b in ((0,1),(0,2),(1,2)):
        pending = np.flatnonzero(~done)
        if not len(pending):
            break
        u,v = y[pending,a],y[pending,b]
        with np.errstate(divide="ignore",invalid="ignore"):
            z = u/v
        mid = s//2
        piv = np.partition(z,[mid-1,mid],axis=1)[:,mid-1:mid+1]
        for center in piv.T:
            with np.errstate(invalid="ignore"):
                error = np.abs(u-v*center[:,None])
                scale = np.maximum(np.abs(u),np.abs(v*center[:,None]))
                # A near-zero entry can be dominated by cancellation in _local.
                floor = scale.max(1,keepdims=True)*1e-5
                relative = error/np.maximum(scale+floor,1e-300)
            cut = np.partition(relative,[mid-1,mid],axis=1)[:,mid-1:mid+1]
            ok = ((cut[:,0]<=tol) & (cut[:,1]>10*cut[:,0]) & ~done[pending]
                  & (relative[:,a]>cut[:,0]) & (relative[:,b]>cut[:,0]))
            side[pending[ok]] = relative[ok]<=cut[ok,:1]
            done[pending[ok]] = True
    return side,done


def _gather(x,side):
    z = x.reshape(side.shape)
    return np.stack((z[~side].reshape(len(z),-1),z[side].reshape(len(z),-1)),axis=1).ravel()


@dataclass
class ForwardPlan:
    """Order maps tree positions to native labels. Directions are in tree order."""
    order: np.ndarray
    directions: tuple
    leaf: int
    probes: int
    calls: int
    pivots: tuple

    @property
    def width(self):
        return len(self.order)


@torch.no_grad()
def reveal(apply,width,*,leaf=None,rtol=1e-6):
    """Infer a generic rank-one sibling partition solely from CPU float64 Ax.

    apply accepts row batches X and returns X @ A.T. Requires a common
    permutation of both axes. Rejects ambiguous or inconsistent splits.
    """
    n = index(width)
    if n<4 or n%2 or not 0<rtol<.1:
        raise ValueError("expected even width >=4 and small positive tolerance")
    if leaf is not None:
        leaf = index(leaf)
        if leaf<2 or n%leaf or n//leaf<2 or (n//leaf)&(n//leaf-1):
            raise ValueError("invalid leaf count")
    mv = _Products(apply,n)
    order = np.arange(n)
    basis,pivots = [],[]
    size = n
    while size>=4 and size%2==0 and size!=leaf:
        p = n//size
        y = _local(mv,order,basis,np.broadcast_to(np.arange(3),(p,3)))
        side,valid = _split(y,rtol)
        if not valid.any() and basis and leaf is None:
            break
        # A few nearly canceled columns can spoil a split. Retry only
        # those nodes without mixing, never probe an entire failed level.
        if not valid.all() and 0<sum(~valid)<=min(16,p//2):
            for j in np.flatnonzero(~valid):
                ids = order.reshape(p,size)[j]
                x = np.zeros((3,n))
                x[np.arange(3),ids[:3]] = 1.
                y[j] = mv(x)[:,ids]
                retry,ok = _split(y[j:j+1],rtol)
                side[j],valid[j] = retry[0],ok[0]
        if not valid.all():
            raise ValueError(f"unresolved rank-one split at width {size}: {sum(~valid)} nodes")
        # One local column from each side reveals the opposite output
        # direction. Add a fourth probe only if some child is missing.
        left = (~side[:,:3]).argmax(1)
        right = side[:,:3].argmax(1)
        extra = (side[:,:3].sum(1)%3)==0
        if extra.any():
            # Where needed, replace the last probe by one across the cut.
            pos = (side!=side[:,0:1]).argmax(1)
            y[extra,2] = _local(mv,order,basis,pos[:,None])[extra,0]
            left[extra & side[:,0]] = 2
            right[extra & ~side[:,0]] = 2
        grid = np.arange(p)
        z = np.where(side,y[grid,left],y[grid,right])
        for j in range(len(basis)):
            basis[j] = _gather(basis[j],side)
        order = _gather(order,side)
        u = _gather(z,side).reshape(2*p,-1)
        norm = np.linalg.norm(u,axis=1,keepdims=True)
        if np.any(norm==0):
            raise ValueError("zero incoming interaction")
        u /= norm
        basis.append(u.ravel())
        pivots.append(mv.count)
        size //= 2
    if not basis:
        raise ValueError("no hierarchy detected")
    return ForwardPlan(order,tuple(basis),size,mv.count,mv.calls,tuple(pivots))
