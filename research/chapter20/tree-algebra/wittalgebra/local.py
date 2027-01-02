"""Store the interaction of two sibling crossings at the level where it arose."""
from dataclasses import dataclass
import torch

from .tree import _bytes, _input, _native, _block_apply, _swap
from .algebra import _matched, _align, _assemble


@dataclass(frozen=True)
class BlockProduct:
    """Compiled product with within-child updates kept at their original scale."""
    leaves: torch.Tensor
    order: torch.Tensor
    terms: dict

    @property
    def nbytes(self):
        return (_bytes(self.leaves)+_bytes(self.order)
                +sum(_bytes(z) for row in self.terms.values() for z in row if z is not None))

    def diagonal(self):
        """Return the n diagonal entries of AB in external order."""
        y = self.leaves.diagonal(dim1=1,dim2=2).flatten().clone()
        for w,v,u,z,cross in self.terms.values():
            if cross is not None:
                y.add_(((u @ cross)*v).sum(-1).flatten())
        return _native(y,self.order,y.shape)

    def __call__(self,x):
        a = _input(x,self.order,self.leaves.dtype)
        k,n = a.shape
        g,b,_ = self.leaves.shape
        y = (self.leaves @ a.T.reshape(g,b,k)).reshape(n,k)
        for h,(w,v,u,z,cross) in self.terms.items():
            rhs = a.T.reshape(h,n//h,k)
            if v is not None:
                coef = v.mT @ rhs
                y = y+(w @ _swap(coef)).reshape(n,k)
            if u is not None:
                coeff = _swap(z.mT @ rhs)
                if cross is not None:
                    coeff = coeff+cross @ coef
                y = y+(u @ coeff).reshape(n,k)
        return _native(y.T,self.order,x.shape)

    def as_tree(self):
        """Distribute the local diagonal updates to obtain standard sibling blocks."""
        off,diagonal = {},{}
        for h,(w,v,u,z,cross) in self.terms.items():
            off[h] = [(a,b) for a,b in ((w,v),(u,z)) if a is not None]
            if cross is not None:
                if u.size(2)<=v.size(2):
                    diagonal[h] = u,v @ cross.mT
                else:
                    diagonal[h] = u @ cross,v
        return _assemble(self.leaves.clone(),self.order,off,diagonal)


@torch.no_grad()
def block_product(left,right):
    """Compute AB on aligned subtrees. Keeps bounded-rank inputs at O(n log n) storage."""
    a,b = _matched(left,right)
    b = _align(a,b)
    n = a.width
    terms = {}
    for h in sorted(a.edges.keys() | b.edges.keys()):
        w,v,u,z,cross = None,None,None,None,None
        if h in b.edges:
            ub,v = b.edges[h]
            w = _block_apply(a.leaves,a.edges,ub.reshape(n,-1),after=h).reshape_as(ub)
        if h in a.edges:
            u,va = a.edges[h]
            z = _block_apply(b.leaves,b.edges,va.reshape(n,-1),after=h,transpose=True).reshape_as(va)
        if u is not None and v is not None:
            cross = _swap(va.mT @ ub)
        terms[h] = w,v,u,z,cross
    return BlockProduct(a.leaves @ b.leaves,a.order,terms)
