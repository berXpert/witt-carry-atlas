"""Fit the values after forward-only discovery, with explicit access accounting."""
from dataclasses import dataclass
from operator import index

import numpy as np
import torch
from witttree import TreeProjection
from witthier.sketch import OrderedTree

from .symmetric import SymmetricTree
from .forward import ForwardPlan,_Products,reveal


@dataclass(frozen=True)
class ProductReport:
    method: str
    discovery: int
    fit_forward: int
    fit_adjoint: int
    validation: int
    relative_errors: tuple

    @property
    def forward(self):
        return self.discovery+self.fit_forward+self.validation


def _solve_dual(mv,plan,tree,extra,rng):
    """Recover column coefficients independently, grouped by input leaf."""
    n,b = plan.width,plan.leaf
    depth = len(plan.directions)
    k = b+depth+extra
    x = rng.normal(size=(k,n))
    y = np.empty_like(x)
    for start in range(0,k,4):
        part = x[start:start+4]
        z = np.empty_like(part)
        z[:,plan.order] = part
        y[start:start+4] = mv(z)[:,plan.order]
    levels = []
    for j,u in enumerate(plan.directions):
        h = 2<<j
        level = np.einsum("kij,ij->ik",x.reshape(k,h,-1),u.reshape(h,-1))
        levels.append(level)
    for start in range(0,n//b,1024):
        end = min(n//b,start+1024)
        ids = np.arange(start,end)
        design = np.empty((len(ids),k,b+depth))
        design[:,:,:b] = x[:,start*b:end*b].reshape(k,-1,b).transpose(1,0,2)
        for j,level in enumerate(levels):
            targets = (ids//(n//b//len(level)))^1
            design[:,:,b+j] = level[targets]
        rhs = y[:,start*b:end*b].reshape(k,-1,b).transpose(1,0,2)
        q,r = np.linalg.qr(design)
        coef = np.linalg.solve(r,q.swapaxes(1,2)@rhs)
        tree.blocks[start:end,0].copy_(torch.from_numpy(coef[:,:b]))
        for j,edge in enumerate(tree.edges.values()):
            edge.down.view(-1,b)[start:end].copy_(torch.from_numpy(coef[:,b+j]))

def _solve_paired(mv,plan,tree,batch):
    """For general nonsymmetric maps, mix columns in opposite halves."""
    n,b = plan.width,plan.leaf
    half,q = n//2,n//4
    basis = plan.directions
    down = [edge.down.numpy().reshape(-1) for edge in tree.edges.values()]
    blocks = tree.blocks.numpy()[:,0]
    if len(basis)<2:
        # No independent inner sibling to disambiguate the two inputs.
        for start in range(0,n,batch):
            ids = np.arange(start,min(n,start+batch))
            rows = np.arange(len(ids))
            x = np.zeros((len(ids),n))
            x[rows,plan.order[ids]] = 1
            y = mv(x)[:,plan.order].reshape(len(ids),2,b)
            blocks[ids//b,:,ids%b] = y[rows,ids//b]
            targets = (ids//b)^1
            down[0][ids] = (y[rows,targets]*basis[0].reshape(2,b)[targets]).sum(1)
        return

    # Each top direction restricted to a quarter must have a component
    # independent of the nested incoming direction on that quarter.
    u,v = basis[0].reshape(4,q),basis[1].reshape(4,q)
    perp = u-v*(v*u).sum(1,keepdims=True)
    denom = (perp*u).sum(1,keepdims=True)
    if (denom<1e-12).any():
        raise ValueError("top and nested directions are nearly collinear")
    dual = perp/denom
    for quarter in (0,1):
        for start in range(quarter*q,(quarter+1)*q,batch):
            ids = np.arange(start,min((quarter+1)*q,start+batch))
            rows = np.arange(len(ids))
            x = np.zeros((len(ids),n))
            x[rows,plan.order[ids]] = 1
            x[rows,plan.order[ids+half]] = 1
            y = np.ascontiguousarray(mv(x)[:,plan.order])
            for side in (0,1):
                opposite = 2*side+(quarter^1)
                a = y[:,opposite*q:(opposite+1)*q]@dual[opposite]
                down[0][ids+(1-side)*half] = a
                region = slice(side*half,(side+1)*half)
                y[:,region] -= a[:,None]*basis[0][region]
            # After subtraction, each half contains just its own column.
            for side in (0,1):
                source = ids+side*half
                for j in range(1,len(basis)):
                    h = 2<<j
                    targets = (source//(n//h))^1
                    part = y.reshape(len(ids),h,-1)[rows,targets]
                    u = basis[j].reshape(h,-1)[targets]
                    down[j][source] = (part*u).sum(1)
                blocks[source//b,:,source%b] = y.reshape(len(ids),-1,b)[rows,source//b]

@torch.no_grad()
def fit_products(apply,width,*,plan=None,leaf=None,symmetric=False,tie=False,adjoint=None,
                 extra=8,batch=16,checks=5,seed=123,dtype=torch.float32,tolerance=1e-5):
    """Fit a hidden rank-one hierarchy, returning (trainable operator, report).

    Default forward-only fitting costs width/2 additional vectors for >=2
    levels, width for one level. Use symmetric=True only for symmetric
    maps, or supply an explicit adjoint to fit in leaf+depth+extra vectors.
    With symmetry declared, tie=True packs leaf triangles and shares each
    sibling interaction across directions, preserving symmetry during training.
    Callbacks receive CPU float64 row batches, one vector per row.
    """
    n = index(width)
    extra,batch,checks = map(index,(extra,batch,checks))
    if tie and not symmetric:
        raise ValueError("tying requires declared symmetry")
    if (symmetric and adjoint is not None) or min(batch,checks)<1 or extra<0:
        raise ValueError("invalid probe options")
    if dtype not in (torch.float32,torch.float64) or not 0<tolerance<1:
        raise ValueError("invalid storage dtype or validation tolerance")
    if plan is None:
        plan = reveal(apply,n,leaf=leaf)
    if not isinstance(plan,ForwardPlan) or plan.width!=n or (leaf and leaf!=plan.leaf):
        raise ValueError("incompatible plan")
    fwd = _Products(apply,n)
    adj = _Products(adjoint,n) if adjoint is not None else None
    rng = np.random.default_rng(seed)
    ranks = {2<<j:1 for j in range(len(plan.directions))}
    with torch.random.fork_rng(devices=[]):
        tree = TreeProjection(n,n,n//plan.leaf,ranks).double()
    for edge,u in zip(tree.edges.values(),plan.directions):
        edge.up.view(-1).copy_(torch.from_numpy(u))
    if symmetric or adj is not None:
        _solve_dual(fwd if symmetric else adj,plan,tree,extra,rng)
        method = "symmetric" if symmetric else "adjoint"
    else:
        _solve_paired(fwd,plan,tree,batch)
        method = "forward"
    before = fwd.count
    model = OrderedTree(tree,plan.order)
    if tie:
        model = SymmetricTree(model)
        method = "tied"
    model = model.to(dtype)
    errors = []
    for start in range(0,checks,4):
        x = rng.normal(size=(min(4,checks-start),n))
        target = fwd(x)
        result = model(torch.from_numpy(x).to(dtype)).double().numpy()
        err = np.linalg.norm(target-result,axis=1)/np.maximum(np.linalg.norm(target,axis=1),1e-300)
        errors.extend(err.tolist())
    if not np.isfinite(errors).all() or max(errors)>tolerance:
        raise ValueError(f"held-out validation failed: maximum relative error {max(errors):.3g}")
    return model,ProductReport(method,plan.probes,before,adj.count if adj else 0,checks,tuple(errors))
