"""Snapshots of square hierarchical operators. Input row batches [..., n].
At level h the block from child j^1 to j equals U[j] @ V[j^1].T.
"""
from dataclasses import dataclass
import math

import torch
from witttree import TreeProjection, levels
from witthier.sketch import OrderedTree
from wittprobe import SymmetricTree, CompactTree, Peeled


def _swap(z):
    return z.reshape(-1,2,*z.shape[1:]).flip(1).flatten(0,1)


def _bytes(t):
    return t.numel()*t.element_size()


def _input(x,order,dtype):
    if not x.ndim or x.shape[-1]!=len(order) or x.device.type!="cpu" or x.dtype!=dtype:
        raise ValueError(f"expected CPU {dtype} row batches with width {len(order)}")
    return x.reshape(-1,len(order)).index_select(1,order)


def _native(x,order,shape):
    x = x.reshape(-1,len(order))
    return x.new_empty(x.shape).index_copy_(1,order,x).reshape(shape)


def _block_apply(leaves,edges,x,*,after=1,transpose=False):
    """Apply only the block diagonal below 'after' to x [width, rhs]."""
    g,b,_ = leaves.shape
    n,k = x.shape
    blocks = leaves.mT if transpose else leaves
    y = (blocks @ x.reshape(g,b,k)).reshape(n,k)
    for h,(u,v) in edges.items():
        if h<=after:
            continue
        if transpose:
            u,v = v,u
        s = n//h
        t = v.mT @ x.reshape(h,s,k)
        y = y+(u @ _swap(t)).reshape(n,k)
    return y


@dataclass(frozen=True)
class Tree:
    """CPU tensor snapshot. Use snapshot() to import a fitted module."""
    leaves: torch.Tensor
    edges: dict
    order: torch.Tensor

    def __post_init__(self):
        g,b,c = self.leaves.shape
        hs = levels(g)
        if (b!=c or b<=0 or self.leaves.device.type!="cpu"
                or self.leaves.dtype not in (torch.float32,torch.float64)):
            raise ValueError("expected real square leaf blocks on CPU")
        if (self.order.shape!=(g*b,) or self.order.dtype!=torch.int64
                or self.order.device.type!="cpu"
                or not torch.equal(self.order.sort().values,torch.arange(g*b))):
            raise ValueError("expected a shared permutation")
        for h,(u,v) in self.edges.items():
            if (h not in hs or u.ndim!=3 or u.shape[:2]!=(h,g*b//h)
                    or u.shape!=v.shape or u.shape[2]<1
                    or any(t.dtype!=self.leaves.dtype or t.device.type!="cpu" for t in (u,v))):
                raise ValueError("invalid sibling factors")

    @property
    def width(self):
        return self.order.numel()

    @property
    def ranks(self):
        return {h:u.size(-1) for h,(u,v) in self.edges.items()}

    @property
    def nbytes(self):
        state = [self.leaves,self.order]
        for u,v in self.edges.values():
            state.extend([u] if u is v else [u,v])
        return sum(map(_bytes,state))

    def __call__(self,x,*,transpose=False):
        z = _input(x,self.order,self.leaves.dtype)
        y = _block_apply(self.leaves,self.edges,z.T,transpose=transpose)
        return _native(y.T,self.order,x.shape)

    @property
    def T(self):
        return Tree(self.leaves.mT,{h:(v,u) for h,(u,v) in self.edges.items()},self.order)

    def shifted(self,alpha):
        if not math.isfinite(alpha):
            raise ValueError("expected finite shift")
        blocks = self.leaves.clone()
        blocks.diagonal(dim1=-2,dim2=-1).add_(alpha)
        return Tree(blocks,self.edges,self.order)


@torch.no_grad()
def snapshot(model,*,dtype=None):
    """Detach and copy a common-order tree, padding heterogeneous levels.

    Existing Tree snapshots are shared when their precision already matches.
    No weight or projection is expanded into an n by n matrix.
    """
    if dtype not in (None,torch.float32,torch.float64):
        raise ValueError("choose float32 or float64")
    if isinstance(model,Tree) and dtype in (None,model.leaves.dtype):
        return model
    def copy(t):
        return t.detach().to(device="cpu",dtype=dtype or t.dtype,copy=True).contiguous()
    if isinstance(model,Tree):
        edges = {}
        for h,(u,v) in model.edges.items():
            a = copy(u)
            edges[h] = a,a if u is v else copy(v)
        return Tree(copy(model.leaves),edges,model.order.clone())
    if isinstance(model,Peeled):
        model = model.to_projection()
    if isinstance(model,TreeProjection):
        order = torch.arange(model.i)
    elif isinstance(model,(OrderedTree,SymmetricTree,CompactTree)):
        order = model.order.detach().cpu().clone()
    else:
        raise TypeError("expected a discovered tree or a TreeProjection")
    if isinstance(model,SymmetricTree):
        b = model.leaf
        blocks = model.triangles.index_select(1,model.unpack).reshape(-1,b,b)
        factors = [copy(w.unsqueeze(-1)) for w in model.factors]
        return Tree(copy(blocks),{len(w):(w,w) for w in factors},order)
    if isinstance(model,CompactTree):
        blocks = copy(model.blocks)
        edges = {}
        for h in levels(len(blocks)):
            groups = [group for group in model.groups if group.h==h]
            rank = max((q.up.size(-1) for q in groups),default=0)
            if rank:
                u = blocks.new_zeros(h,len(order)//h,rank)
                v = torch.zeros_like(u)
                for group in groups:
                    ids,r = group.ids.cpu(),group.up.size(-1)
                    u[ids,:,:r] = copy(group.up)
                    v[ids^1,:,:r] = copy(group.down.mT)
                edges[h] = u,v
        return Tree(blocks,edges,order)
    if isinstance(model,OrderedTree):
        if model.columns is not None and not torch.equal(model.order,model.columns):
            raise ValueError("row and column partitions must coincide")
        model = model.projection
    if model.parts!=1 or model.i!=model.o or model.bias is not None or "1" in model.edges:
        raise ValueError("require a square linear sibling tree, no bias or global factor")
    return Tree(copy(model.blocks[:,0]),
                {e.h:(copy(e.up[:,0]),copy(e.down.mT)) for e in model.edges.values()},order)
