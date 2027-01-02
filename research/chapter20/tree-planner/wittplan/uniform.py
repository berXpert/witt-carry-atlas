"""Discover balanced groups with a common, constant cross-block value per pair."""
from dataclasses import dataclass
from operator import index

import numpy as np
import torch
from wittalgebra import Tree
from witttree import levels


@dataclass(frozen=True)
class Uniform:
    """Diagonal leaves and one scalar per unordered pair of siblings."""
    order: torch.Tensor
    leaves: torch.Tensor
    rates: tuple

    @property
    def nbytes(self):
        return sum(t.numel()*t.element_size() for t in (self.order,self.leaves,*self.rates))

    def __call__(self,x):
        if (x.ndim==0 or x.shape[-1]!=len(self.order) or x.device.type!="cpu"
                or self.leaves.dtype!=x.dtype):
            raise ValueError("expected matching CPU row batches")
        n,b = len(self.order),self.leaves.size(1)
        z = x.reshape(-1,n).index_select(1,self.order).reshape(-1,n//b,b)
        local = (z.transpose(0,1) @ self.leaves.mT).transpose(0,1)
        sums = [z.sum(2)]
        for _ in self.rates[1:]:
            sums.append(sums[-1].reshape(len(z),-1,2).sum(2))
        field = x.new_zeros(len(z),1)
        for c,t in zip(self.rates,reversed(sums)):
            ext = t.reshape(len(z),-1,2).flip(2)*c[None,:,None]
            field = (field[:,:,None]+ext).flatten(1)
        y = (local+field[:,:,None]).reshape(-1,n)
        return y.new_empty(y.shape).index_copy_(1,self.order,y).reshape_as(x)

    def tree(self):
        """Adapt the compressed fit to wittalgebra without dense global weights."""
        edges = {}
        for c in self.rates:
            h = 2*len(c)
            s = len(self.order)//h
            u = c.abs().sqrt()[:,None].repeat(1,2)
            u[:,0] *= c.sign()
            w = u.reshape(h,1,1).expand(h,s,1)
            edges[h] = w,w
        return Tree(self.leaves,edges,self.order)


@dataclass(frozen=True)
class UniformReport:
    depth: int
    leaf: int
    checks: int
    relative_errors: tuple

    @property
    def probes(self):
        return self.depth+self.leaf+self.checks


def _partition(y,tol):
    # A value occurring exactly half the time occupies at least one of
    # the two central positions. It must not contain the excited pivot.
    n,s = y.shape
    k = s//2
    med = np.partition(y,(k-1,k),axis=1)[:,k-1:k+1]
    mask = np.zeros_like(y,dtype=bool)
    value = np.zeros(n)
    good = np.zeros(n,dtype=bool)
    for center in med.T:
        candidate = np.abs(y-center[:,None])<=tol*np.maximum(1.,np.abs(center[:,None]))
        valid = (candidate.sum(axis=1)==k)&~candidate[:,0]
        if np.any(valid&good&np.any(candidate!=mask,axis=1)):
            raise ValueError("ambiguous equal-size responses")
        mask[valid] = candidate[valid]
        value[valid] = center[valid]
        good |= valid
    if not good.all():
        raise ValueError(f"no uniform split at node width {s} in {int((~good).sum())} nodes")
    return mask,value


@torch.no_grad()
def discover_uniform(apply,width,*,leaf=8,dtype=torch.float32,checks=5,
                     seed=35,split_tol=1e-13,max_error=1e-5):
    """Fit from CPU float64 row batches X -> X @ A.T.

    Known leaf size. Each off-diagonal sibling rectangle must be constant
    and equal to the reverse rectangle. Require identifiable pivot groups.
    Reject ambiguous splits and bad held-out fits. No adjoint is used.
    """
    n,b,checks = map(index,(width,leaf,checks))
    if (n<2 or b<1 or n%b or checks<1 or not 0<=split_tol<1 or not 0<max_error<1
            or dtype not in (torch.float32,torch.float64)):
        raise ValueError("invalid dimensions, precision or error thresholds")
    hs = levels(n//b)
    def query(x):
        y = apply(x)
        if (not isinstance(y,torch.Tensor) or y.shape!=x.shape or y.device.type!="cpu"
                or y.dtype!=torch.float64 or not torch.isfinite(y).all()):
            raise ValueError("apply must return finite CPU float64 rows of the input shape")
        return y
    order = np.arange(n,dtype=np.int64)
    external = np.zeros(1)
    rates = []
    for h in hs:
        nodes = order.reshape(h//2,-1)
        x = torch.zeros(1,n,dtype=torch.float64)
        x[0,torch.from_numpy(nodes[:,0])] = 1.
        y = query(x).numpy()[0,nodes]
        mask,value = _partition(y,split_tol)
        rates.append(torch.from_numpy(value-external).to(dtype))
        # The next probes double all outside contributions and add
        # one pivot from the other child, common across this child.
        external = np.repeat(external+value,2)
        order = np.stack((nodes[~mask].reshape(h//2,-1),nodes[mask].reshape(h//2,-1)),axis=1).ravel()
    ids = torch.from_numpy(order)
    x = torch.zeros(b,n,dtype=torch.float64)
    x[torch.arange(b)[:,None],ids.reshape(-1,b).T] = 1.
    y = query(x).index_select(1,ids).reshape(b,-1,b)
    leaves = y.permute(1,2,0)-torch.from_numpy(external)[:,None,None]
    op = Uniform(ids,leaves.to(dtype).contiguous(),tuple(rates))
    x = torch.randn(checks,n,dtype=torch.double,generator=torch.Generator().manual_seed(seed))
    ref = query(x)
    err = (ref-op(x.to(dtype)).double()).norm(dim=1)/ref.norm(dim=1).clamp_min(1e-300)
    if not torch.isfinite(err).all() or err.max()>max_error:
        raise ValueError("uniform fit failed held-out validation")
    return op,UniformReport(len(hs),b,checks,tuple(err.tolist()))
