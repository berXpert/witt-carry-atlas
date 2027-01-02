"""Choose between two-factor execution, reassociation and permanent folding."""
from copy import deepcopy
from dataclasses import dataclass
from operator import index
import math

import torch
from torch.nn import functional as F
from wittalgebra.observe import IOProjection


@dataclass(frozen=True)
class ProductCost:
    rows: int
    input: int
    output: int
    rank: int
    factored: int
    associated: int
    folded: int


def product_cost(rows,i,o,r):
    """Scalar multiply-accumulates for X (U D).T, excluding bias."""
    n,i,o,r = map(index,(rows,i,o,r))
    if min(n,i,o,r)<1:
        raise ValueError("all dimensions must be positive")
    return ProductCost(n,i,o,r,n*r*(i+o),(r+n)*i*o,n*i*o)


class Product(IOProjection):
    """Keep U,D and their gradients even when contracting U@D first."""
    def forward(self,x,start=0,end=None):
        end = self.parts if end is None else end
        if not 0<=start<end<=self.parts:
            raise ValueError("invalid output slice")
        if self.down is not None and x.numel():
            cost = product_cost(x.numel()//self.i,self.i,self.o*(end-start),len(self.down))
            if cost.associated<cost.factored:
                rows = slice(start*self.o,end*self.o)
                return F.linear(x,self.up[rows]@self.down,self.bias[rows])
        return super().forward(x,start,end)


def costs(model,rows):
    """Unsplit fitted maps, using one input row count per module."""
    return {k:product_cost(rows,m.i,len(m.up),len(m.down))
            for k,m in model.named_modules()
            if type(m) is IOProjection and m.down is not None}


def _convert(model,make):
    layers = {k:m for k,m in model.named_modules()
              if type(m) is IOProjection and m.down is not None}
    if not layers:
        raise ValueError("no ordinary factorized projections")
    owned = [id(p) for m in layers.values() for p in m.parameters()]
    unique = set(owned)
    if (len(owned)!=len(unique) or
            sum(id(p) in unique for _,p in model.named_parameters(remove_duplicate=False))!=len(owned)):
        raise ValueError("shared projection parameters are unsupported")
    if any(not p.requires_grad for m in layers.values() for p in m.parameters()):
        raise ValueError("expected trainable factors")
    replacements = {}
    for k,m in layers.items():
        new = make(k,m)
        if new is not None:
            replacements[id(m)] = new.train(m.training)
    return deepcopy(model,replacements)


def reassociate(model):
    """Return a new model with a shape-dependent exact-arithmetic program.

    All trained parameter names and shapes are unchanged. Floating-point
    products in another order can round differently. Build a new optimizer
    or load a compatible state on the new model before training.
    """
    def build(k,m):
        return Product(m.down,m.up,m.bias,m.parts)
    return _convert(model,build)


@torch.no_grad()
def fold_expensive(model,*,names=None):
    """Return an independent model for inference or a fresh optimizer restart.

    One-time product formation replaces costly factor pairs by dense weights.
    This changes the optimizer parameterization. No training equivalence is
    implied. The output bias and any stacked output slicing are preserved.
    """
    eligible = {k for k,c in costs(model,1).items() if c.folded<c.factored}
    chosen = eligible if names is None else set(names)
    if not chosen<=eligible:
        raise ValueError("select only factor pairs with a smaller dense product")
    def build(k,m):
        if k in chosen:
            return IOProjection(None,m.up@m.down,m.bias,m.parts)
    return _convert(model,build)


def choose_products(reference,*,batches,optimizer,advance,probe,rows,
                    horizons=(1,4),limit=.2):
    """Try cumulative folds in descending savings order on training data.

    Compare to the original run using relative change in centered logits.
    Select the cheapest candidate whose worst observed change discrepancy
    is <= limit. Identity is always admissible. The full shadow copies are
    discarded and the selected model is returned at its initial state.
    """
    from wittpath import select_path
    if not math.isfinite(limit) or limit<0:
        raise ValueError("invalid tolerance")
    table = costs(reference,rows)
    savings = {k:c.factored-c.folded for k,c in table.items() if c.folded<c.factored}
    if not savings:
        return deepcopy(reference),dict(chosen=[],limit=limit,trials=[],savings=0)
    order = sorted(savings,key=savings.get,reverse=True)
    sizes = sorted(set([1,(len(order)+1)//2,len(order)]))
    candidates = {n:fold_expensive(reference,names=order[:n]) for n in sizes}
    result = select_path(reference,candidates,batches=batches,optimizer=optimizer,
                         advance=advance,probe=probe,horizons=horizons,center=True)
    trials = []
    for n in sizes:
        diagnostics = result.diagnostics[n]
        errors = [d["error"] for d in diagnostics[1:]]
        error = max(errors) if all(map(math.isfinite,errors)) else math.inf
        trials.append(dict(count=n,savings=sum(savings[k] for k in order[:n]),
                           error=error,points=diagnostics))
    chosen = max((r["count"] for r in trials if r["error"]<=limit),default=0)
    info = dict(chosen=order[:chosen],limit=limit,trials=trials,
                savings=sum(savings[k] for k in order[:chosen]))
    return (candidates[chosen] if chosen else deepcopy(reference)),info
