"""Two-scale token attention for noncausal source keys and values."""
import copy
from math import log
from operator import index

import torch
from torch.nn import functional as F


def _options(mode, block, refine):
    block, refine = index(block), index(refine)
    if mode not in ("dynamic", "static", "salient") or block < 1 or refine < 0:
        raise ValueError("expected dynamic/static/salient, positive block and nonnegative refine")
    return block, refine


def score_count(length, *, block=8, refine=1, mode="dynamic"):
    """Query-key dot products per query and head, including coarse routing.

    This is a logical interaction count. It excludes pooling, gathering,
    softmax, top-k, projection and cache costs. A partial block is charged
    at padded size if selected. Exact fallback bypasses all routing.
    """
    block, refine = _options(mode, block, refine)
    length = index(length)
    if length < 1:
        raise ValueError("length must be positive")
    groups = (length + block - 1) // block
    if block == 1 or refine >= groups:
        return length
    return groups*(2 if mode == "salient" and refine else 1) + block*refine


def hierarchical_attention(q, k, v, *, mode="dynamic", block=8, refine=1, cross=False):
    """Approximate unmasked attention in [batch, heads, tokens, channels] order.

    All participating keys must already be visible to every query. Do not
    use on a causal self-attention matrix. For each head and query, keep
    the highest-scoring blocks at token resolution. The static control
    opens blocks at the query position (wrapping around) in self-attention
    or the last source blocks in cross-attention. Unopened blocks use mean
    keys and values with a log multiplicity adjustment. The salient mode
    also scores the maximum-norm key in every block to detect rare peaks.
    """
    block, refine = _options(mode, block, refine)
    if (q.ndim != 4 or k.ndim != 4 or v.ndim != 4 or q.shape[:2] != k.shape[:2]
            or q.size(-1) != k.size(-1) or k.shape[:3] != v.shape[:3]
            or not k.size(-2) or not k.size(-1) or not v.size(-1)):
        raise ValueError("incompatible query, key and value shapes")
    batch, heads, tokens, dim = q.shape
    length = k.size(-2)
    groups = (length + block - 1) // block
    if block == 1 or refine >= groups:
        return F.scaled_dot_product_attention(q, k, v)
    pad = groups*block - length
    if pad:
        sizes = q.new_full((groups,), block)
        sizes[-1] -= pad
        log_size = sizes.log()
    else:
        log_size = log(block)

    def summarize(x):
        if pad:
            x = F.pad(x, (0, 0, 0, pad))
        tiles = x.unflatten(2, (groups, block))
        avg = tiles.sum(-2)/sizes[:, None] if pad else tiles.mean(-2)
        return tiles, avg

    keys, key_mean = summarize(k)
    values, val_mean = summarize(v)
    scale = dim**-.5
    coarse = (q @ key_mean.transpose(-1, -2))*scale + log_size
    if not refine:
        return coarse.softmax(-1) @ val_mean

    if mode == "salient":
        # The maximum of two lower bounds on block mass. This representative
        # only steers routing and is never added to the attention softmax.
        rare = keys.square().sum(-1).argmax(-1, keepdim=True)
        rare_key = keys.gather(-2, rare[..., None].expand(-1,-1,-1,-1,dim)).squeeze(-2)
        peak = (q @ rare_key.transpose(-1, -2))*scale
        chosen = torch.maximum(coarse, peak).topk(refine, sorted=False).indices
    elif mode == "dynamic":
        chosen = coarse.topk(refine, sorted=False).indices
    elif cross:
        chosen = torch.arange(groups-refine, groups, device=q.device)
        chosen = chosen.expand(batch, heads, tokens, refine)
    else:
        local = torch.arange(tokens, device=q.device)[:, None] // block
        chosen = (local - torch.arange(refine, device=q.device)) % groups
        chosen = chosen.expand(batch, heads, tokens, refine)
    offsets = torch.arange(batch*heads, device=q.device).view(batch, heads, 1, 1)
    ids = (chosen + offsets*groups).flatten()

    def gather(x):
        # Only gather the selected blocks. No full token-pair score matrix.
        selected = x.flatten(0, 2).index_select(0, ids)
        return selected.reshape(batch, heads, tokens, refine*block, x.size(-1))

    selected_keys = gather(keys)
    fine = (q.unsqueeze(-2) @ selected_keys.transpose(-1, -2)).squeeze(-2)*scale
    if pad:
        rows = chosen[..., None]*block + torch.arange(block, device=q.device)
        fine = fine.masked_fill(rows.flatten(-2) >= length, -torch.inf)
    # Remove each opened summary exactly once to avoid double counting.
    coarse = coarse.scatter(-1, chosen, -torch.inf)
    prob = torch.cat((coarse, fine), -1).softmax(-1)
    residual = prob[..., groups:].unsqueeze(-2) @ gather(values)
    return prob[..., :groups] @ val_mean + residual.squeeze(-2)


def route_model(model, *, mode="dynamic", block=8, refine=1):
    """Copy a wittrank encoder-decoder and route its source attention.

    Encoder self-attention and decoder cross-attention have unrestricted
    access to source positions. Keep causal decoder self-attention intact.
    There are no new trainable parameters. Reapply this adapter on load or
    after a dense weight export. The policy is a runtime choice.
    """
    from wittrank.model import Attention, rotate

    block, refine = _options(mode, block, refine)

    class SourceAttention(Attention):
        def __init__(self, old):
            torch.nn.Module.__init__(self)
            self.h, self.d, self.g = old.h, old.d, old.g
            self.qkv, self.out = old.qkv, old.out
            self.training = old.training

        def forward(self, x, q, memory=None, causal=False, cache=None):
            if causal or (cache is not None and memory is None):
                raise ValueError("routing requires noncausal source keys")
            basis = q if self.g > 1 else None
            if basis is not None:
                x = rotate(x, basis.T)
            if memory is None:
                query, k, v = self.qkv(x).chunk(3, -1)
                k, v = self.heads(k), self.heads(v)
            else:
                query = self.qkv(x, 0, 1)
                if cache is not None and "kv" in cache:
                    k, v = cache["kv"]
                else:
                    if basis is not None:
                        memory = rotate(memory, basis.T)
                    k, v = self.qkv(memory, 1, 3).chunk(2, -1)
                    k, v = self.heads(k), self.heads(v)
                    if cache is not None:
                        cache["kv"] = k, v
            y = hierarchical_attention(self.heads(query), k, v, mode=mode,
                                       block=block, refine=refine, cross=memory is not None)
            return rotate(self.out(y.transpose(1, 2).reshape_as(x)), basis)

    result = copy.deepcopy(model)
    for idx in (0, 3):
        old = result.layers[idx]
        if not isinstance(old, Attention):
            raise TypeError("expected wittrank-compatible source attention")
        result.layers[idx] = SourceAttention(old)
    return result
