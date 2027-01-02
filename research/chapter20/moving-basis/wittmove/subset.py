"""Sufficient statistics for likelihood with a frozen vocabulary complement."""
import torch
from torch.nn import functional as F


@torch.no_grad()
def pack_logits(logits,target,indices):
    """Return a selected logit bank, target and constant NLL offset.

    logits is [tokens, vocabulary]. Only the selected columns may change.
    No renormalization over a truncated vocabulary. Inputs are left intact.
    """
    if (logits.ndim!=2 or not logits.is_floating_point() or target.shape!=(len(logits),)
            or indices.ndim!=1 or not 0<len(indices)<logits.shape[1]
            or indices.dtype!=torch.long or target.dtype!=torch.long
            or len(indices.unique())!=len(indices) or indices.min()<0 or indices.max()>=logits.shape[1]
            or logits.device!=indices.device or logits.device!=target.device or
            (target<0).any() or (target>=logits.shape[1]).any() or not torch.isfinite(logits).all()):
        raise ValueError("invalid logits, targets or selected indices")
    other = logits.clone()
    other[:,indices] = -torch.inf
    outside = other.logsumexp(1)
    reduced = torch.cat((logits[:,indices],outside[:,None]),dim=1)
    lookup = target.new_full((logits.size(1),),len(indices))
    lookup[indices] = torch.arange(len(indices),device=target.device)
    mapped = lookup[target]
    offset = torch.where(mapped==len(indices),outside-logits.gather(1,target[:,None]).flatten(),0.)
    return reduced,mapped,offset


def subset_nll(delta,packed):
    """Unreduced full-vocabulary NLL, differentiable in selected-logit offsets."""
    bank,target,offset = packed
    if delta.shape!=bank[:,:-1].shape:
        raise ValueError("expected one correction per selected logit per row")
    return F.cross_entropy(bank+F.pad(delta,(0,1)),target,reduction="none")+offset
