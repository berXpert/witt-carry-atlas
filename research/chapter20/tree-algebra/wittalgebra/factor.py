"""Reusable hierarchical inverse action and signed log determinant."""
from dataclasses import dataclass
import torch
from .tree import snapshot, _bytes, _input, _native


def _invert(a,where):
    if not torch.isfinite(a).all():
        raise ValueError(f"non-finite {where}")
    lu,piv,info = torch.linalg.lu_factor_ex(a)
    if info.any():
        raise ValueError(f"singular {where}, block {int(info.nonzero()[0,0])}")
    d = lu.diagonal(dim1=-2,dim2=-1)
    swaps = (piv!=torch.arange(1,a.size(-1)+1)).sum()
    sign = 1-2*(int(swaps+(d<0).sum())%2)
    logabs = d.abs().double().log().sum().item()
    eye = torch.eye(a.size(-1),dtype=a.dtype).expand_as(a)
    inv = torch.linalg.lu_solve(lu,piv,eye)
    if not torch.isfinite(inv).all():
        raise ValueError(f"non-finite inverse at {where}")
    return inv,sign,logabs


def _update(x,w,v,core):
    h,s,r = w.shape
    k = x.size(1)
    amplitudes = v.mT @ x.reshape(h,s,k)
    weights = core @ amplitudes.reshape(h//2,2*r,k)
    return x-(w @ weights.reshape(h,r,k)).reshape_as(x)


@dataclass(frozen=True)
class Factorization:
    """Apply the inverse without storing an expanded inverse matrix."""
    order: torch.Tensor
    leaf_inverse: torch.Tensor
    stages: tuple
    sign: int
    logabsdet: float

    @property
    def nbytes(self):
        return (_bytes(self.order)+_bytes(self.leaf_inverse)
                +sum(_bytes(t) for stage in self.stages for t in stage))

    def slogdet(self):
        return self.sign,self.logabsdet

    def solve(self,b):
        """Solve Ax=b for a vector or arbitrary row batches [..., width]."""
        z = _input(b,self.order,self.leaf_inverse.dtype)
        g,s,_ = self.leaf_inverse.shape
        x = (self.leaf_inverse @ z.T.reshape(g,s,-1)).reshape(len(self.order),-1)
        for stage in self.stages:
            x = _update(x,*stage)
        return _native(x.T,self.order,b.shape)

    __call__ = solve


@torch.no_grad()
def factorize(model,*,shift=0.,dtype=None):
    """Build the inverse action of A + shift I by block Woodbury updates.

    Requires invertible diagonal subtrees at every level. There is pivoting
    within small blocks only. Use float64 and check the original residual.
    """
    a = snapshot(model,dtype=dtype)
    if shift:
        a = a.shifted(shift)
    leaf,sign,logabs = _invert(a.leaves,"leaf")
    g,b,_ = leaf.shape
    n = g*b
    stages = []
    # Transform all as-yet unused ancestor columns together.
    hs = sorted(a.edges)
    if hs:
        work = torch.cat([a.edges[h][0].reshape(n,-1) for h in hs],dim=1)
        work = (leaf @ work.reshape(g,b,-1)).reshape(n,-1)
    for h in reversed(hs):
        v = a.edges[h][1]
        s,r = v.shape[1:]
        w = work[:,-r:].reshape(h,s,r).clone(memory_format=torch.contiguous_format)
        t = v.mT @ w
        # I + exchange @ diag(t0,t1), followed by a swap of columns
        small = torch.eye(2*r,dtype=w.dtype).repeat(h//2,1,1)
        small[:,:r,r:] = t[1::2]
        small[:,r:,:r] = t[::2]
        inv,sgn,log = _invert(small,f"coupling at level {h}")
        core = inv.roll(r,dims=-1)
        sign *= sgn
        logabs += log
        stages.append((w,v,core))
        if work.size(1)>r:
            work = _update(work[:,:-r],w,v,core)
    return Factorization(a.order,leaf,tuple(stages),sign,logabs)
