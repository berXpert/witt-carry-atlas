"""Nested sibling interactions plus an optional flat low-rank path."""
from operator import index

import torch
from torch import nn
from torch.nn import functional as F


def levels(groups):
    g = index(groups)
    if g < 2 or g & (g-1):
        raise ValueError("expected a power of two >= 2")
    return tuple(1 << i for i in range(1,g.bit_length()))


class Edge(nn.Module):
    """Factor rows are indexed by output child, columns by input child."""
    def __init__(self,i,o,parts,h,r):
        super().__init__()
        self.h = h
        self.down = nn.Parameter(torch.empty(h,r,i//h))
        self.up = nn.Parameter(torch.zeros(h,parts,o//h,r))
        nn.init.uniform_(self.down,-(i//h)**-.5,(i//h)**-.5)

    def forward(self,x,start,end):
        h,r,b = self.down.shape
        if h == 1:
            u = self.up[0,start:end].flatten(0,1)
            return F.linear(F.linear(x,self.down[0]),u)
        # Group features in input order and swap only the r-dimensional summaries.
        v = x.reshape(-1,h,b).transpose(0,1)
        z = torch.bmm(v,self.down.transpose(1,2))
        z = z.reshape(h//2,2,-1,r).flip(1).flatten(0,1)
        u = self.up[:,start:end].flatten(1,2)
        y = torch.bmm(z,u.transpose(1,2))
        return y.view(h,-1,end-start,self.up.shape[2]).permute(1,2,0,3).reshape(
            *x.shape[:-1],(end-start)*h*self.up.shape[2])

    def matrix(self):
        h = self.h
        blocks = []
        for i in range(h):
            j = i^1 if h>1 else i
            v = self.up[i] @ self.down[j]
            blocks.append(F.pad(v,(j*v.size(-1),(h-j-1)*v.size(-1))))
        return torch.cat(blocks,dim=1)


class TreeProjection(nn.Module):
    """Diagonal leaves and corrections between siblings in a binary tree.

    h=1 is an optional unrestricted factor. At h=2,4,...,groups each
    output child j reads just child j^1. The same rank is charged on both
    directions of every sibling pair at that level. Ranks may differ by level.
    """
    def __init__(self,i,o,groups,ranks,*,parts=1,bias=False):
        super().__init__()
        i,o,g,parts = map(index,(i,o,groups,parts))
        choices = (1,)+levels(g)
        if min(i,o,parts)<1 or i%g or o%g:
            raise ValueError("groups must divide input and output widths")
        self.i,self.o,self.parts,self.g = i,o,parts,g
        self.bi,self.bo = i//g,o//g
        self.blocks = nn.Parameter(torch.empty(g,parts,self.bo,self.bi))
        nn.init.uniform_(self.blocks,-self.bi**-.5,self.bi**-.5)
        self.bias = nn.Parameter(torch.zeros(parts*o)) if bias else None
        self.edges = nn.ModuleDict()
        for h,r in sorted(ranks.items()):
            h,r = index(h),index(r)
            if h not in choices or not 0 <= r <= min(i//h,parts*(o//h)):
                raise ValueError(f"invalid rank {r} for level {h}")
            if r:
                self.edges[str(h)] = Edge(i,o,parts,h,r)

    @property
    def ranks(self):
        return {int(k):edge.down.shape[1] for k,edge in self.edges.items()}

    def forward(self,x,start=0,end=None):
        end = self.parts if end is None else end
        if not x.ndim or x.shape[-1]!=self.i or not 0<=start<end<=self.parts:
            raise ValueError("wrong projection input width or part range")
        z = x.reshape(-1,self.g,self.bi).transpose(0,1)
        w = self.blocks[:,start:end].flatten(1,2)
        y = torch.bmm(z,w.transpose(1,2))
        y = y.view(self.g,-1,end-start,self.bo).permute(1,2,0,3).reshape(
            *x.shape[:-1],(end-start)*self.o)
        if self.bias is not None:
            y = y+self.bias[start*self.o:end*self.o]
        for edge in self.edges.values():
            y = y+edge(x,start,end)
        return y

    def matrix(self):
        """Explicit weight in stacked-part order, excluding bias."""
        w = torch.stack([torch.block_diag(*b.unbind()) for b in self.blocks.unbind(1)])
        for edge in self.edges.values():
            w = w+edge.matrix()
        return w.flatten(0,1)
