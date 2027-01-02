"""Choose block sizes and correction ranks from validation-only ablations."""
from dataclasses import dataclass
from operator import index

import torch
from torch.nn import functional as F

from .adaptive import choose
from .model import LanguageModel, Projection
from .fit import fit_model


@dataclass(frozen=True)
class Allocation:
    groups: tuple
    ranks: tuple
    penalties: tuple
    reference_nll: float

    def compress(self,model,**kwargs):
        """Apply the allocation to dense weights. Optional kwargs go to fit_model."""
        return fit_model(model,self.groups,self.ranks,**kwargs)


def target_ranks(scores,budget,reference=4,top=2):
    """Spend total rank on the modules hurt most by the reference blocking.

    All five modules in LanguageModel cost 6*width parameters per rank.
    This heuristic does not optimize validation loss over all assignments.
    """
    budget,top = index(budget),index(top)
    if not 1<=top<=len(scores) or budget<0:
        raise ValueError("invalid target count or rank budget")
    order = sorted(range(len(scores)),key=lambda i:-scores[i][reference])
    base,extra = divmod(budget,top)
    ranks = [0]*len(scores)
    for j,i in enumerate(order[:top]):
        ranks[i] = base+int(j<extra)
    return tuple(ranks)


@torch.no_grad()
def calibrate(model,corpus,*,candidates=(2,4,8),reference=4,budget=40,top=2):
    """Measure one masked module at a time, keeping the input model unchanged.

    Expects a Corpus or equivalent .batches('valid') method. No test examples
    are used. The returned allocation is for the original feature order.
    """
    if not isinstance(model,LanguageModel):
        raise TypeError("expected LanguageModel")
    d = model.config.width
    candidates = tuple(index(g) for g in candidates)
    if reference not in candidates or any(g<2 or d%g for g in candidates):
        raise ValueError("include the reference and use divisors >= 2")
    # Work on a separate plain copy so errors and mode switches are harmless.
    dense = model.dense()
    device = dense.source_pos.device

    def loss():
        total = n = 0
        for src,prefix,target in corpus.batches("valid"):
            logits = dense(src.to(device),prefix.to(device))
            total += F.cross_entropy(logits.flatten(0,1),target.to(device).flatten(),
                                     reduction="sum").item()
            n += target.numel()
        if not n:
            raise ValueError("no validation windows")
        return total/n

    baseline = loss()
    scores = []
    for layer in dense.layers:
        ops = [p for p in layer.modules() if isinstance(p,Projection)]
        original = [p.blocks.clone() for p in ops]
        row = {}
        for g in candidates:
            for op,w in zip(ops,original):
                rows = torch.arange(op.o,device=device)*g//op.o
                cols = torch.arange(op.i,device=device)*g//op.i
                op.blocks.copy_(w*(rows[:,None]==cols[None,:]))
            row[g] = loss()-baseline
        scores.append(row)
        for op,w in zip(ops,original):
            op.blocks.copy_(w)
    groups = choose(scores,d,reference)
    ranks = target_ranks(scores,budget,reference,top)
    if max(ranks)>d:
        raise ValueError("rank budget too high for the targeted modules")
    return Allocation(groups,ranks,tuple(scores),baseline)
