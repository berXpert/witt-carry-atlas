"""Trainable input/output permutations around a compact TreeProjection."""
import torch
from torch import nn
from witttree import fit_projection

from .search import Hierarchy,discover
from .activation import fit_active


class OrderedProjection(nn.Module):
    """Store just the factors and two int32 index vectors. Bias has native order."""
    def __init__(self,tree,plan,bias=None):
        super().__init__()
        self.i,self.o,self.g,self.parts = tree.i,tree.o,tree.g,tree.parts
        if (tree.bias is not None or (self.i,self.o,self.g)!=
                (len(plan.cols),len(plan.rows),plan.groups)):
            raise ValueError("incompatible tree or internal bias")
        if bias is not None and bias.shape!=(self.parts*self.o,):
            raise ValueError("wrong bias shape")
        self.tree = tree
        self.bias = nn.Parameter(bias.detach().clone().to(tree.blocks)) if bias is not None else None
        device = tree.blocks.device
        self.register_buffer("take",torch.tensor(plan.cols,device=device,dtype=torch.int32))
        self.register_buffer("restore",torch.argsort(torch.tensor(plan.rows)).to(device,torch.int32))

    @property
    def ranks(self):
        return self.tree.ranks

    @property
    def hierarchy(self):
        return Hierarchy(tuple(self.restore.argsort().tolist()),tuple(self.take.tolist()),self.g)

    def forward(self,x,start=0,end=None):
        end = self.parts if end is None else end
        if not x.ndim or x.shape[-1]!=self.i:
            raise ValueError("incorrect input width")
        y = self.tree(x.index_select(-1,self.take),start,end)
        y = y.unflatten(-1,(end-start,self.o)).index_select(-1,self.restore).flatten(-2)
        if self.bias is not None:
            y = y+self.bias[start*self.o:end*self.o]
        return y

    def matrix(self):
        w = self.tree.matrix().reshape(self.parts,self.o,self.i)
        return w.index_select(1,self.restore).index_select(2,self.take.argsort()).flatten(0,1)


@torch.no_grad()
def fit_ordered(weight,groups,budget,*,parts=1,bias=None,plan=None,covariance=None,
                ridge=.01,seed=35,global_factor=False):
    """Discover or apply a supplied hierarchy. Inputs and covariance use native order."""
    if plan is None:
        plan = discover(weight,groups,budget,parts=parts,seed=seed)
    if plan.groups!=groups or len(plan.rows)*parts!=weight.size(0):
        raise ValueError("hierarchy disagrees with shape")
    w = plan.reorder(weight)
    if global_factor and covariance is None:
        raise ValueError("the calibrated flat control requires a covariance")
    if covariance is None:
        tree = fit_projection(w,groups,budget,parts=parts)
    else:
        n = weight.size(1)
        if covariance.shape!=(n,n):
            raise ValueError("covariance must be square in input coordinates")
        c = covariance[list(plan.cols)][:,list(plan.cols)]
        fitter = fit_active
        if global_factor:
            from .flat import fit_flat_active
            fitter = fit_flat_active
        tree = fitter(w,groups,budget,c,parts=parts,ridge=ridge)
    return OrderedProjection(tree,plan,bias)
