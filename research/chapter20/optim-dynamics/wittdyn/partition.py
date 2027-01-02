"""Calibrate AdamW dispatch against the local ordinary implementation."""
from functools import lru_cache

import torch


@lru_cache(maxsize=1)
@torch.no_grad()
def fused_probe():
    """Compare moment and weight updates for aligned and short tensors."""
    gen = torch.Generator().manual_seed(127)
    sizes = (1,2,6,8,12,15,16,24,32,48,64,128,384,1536,16384)
    p = [torch.randn(n,generator=gen) for n in sizes]
    q = [v.clone() for v in p]
    opt = torch.optim.AdamW(p,lr=.0015,foreach=False,fused=False)
    try:
        fast = torch.optim.AdamW(q,lr=.0015,fused=True)
        differing = set()
        for _ in range(12):
            for x,y in zip(p,q):
                x.grad = y.grad = torch.randn(x.size(),generator=gen)*.001
            opt.step()
            fast.step()
            for x,y in zip(p,q):
                if not torch.equal(x,y) or any(not torch.equal(v,fast.state[y][k])
                                               for k,v in opt.state[x].items()):
                    differing.add(x.numel())
        return tuple(n for n in sizes if n not in differing)
    except (RuntimeError,TypeError,NotImplementedError):
        return ()


def partition_adamw(params,lr=.001,weight_decay=.01):
    """Return standard PyTorch AdamW with a conservative CPU shape partition.

    Only enable fusion on multiples of 16 if all aligned calibration sizes
    matched. Other sizes keep ordinary single-tensor evaluation. Schedule
    every parameter group. This is a measured heuristic, not a guarantee.
    """
    params = list(params)
    if any(p.device.type!="cpu" or p.dtype!=torch.float32 or not p.is_contiguous()
           for p in params):
        raise ValueError("expected contiguous CPU FP32 parameters")
    allowed = set((16,32,48,64,128,384,1536,16384)).issubset(fused_probe())
    groups = []
    for flag in (False,True):
        part = [p for p in params if (allowed and p.numel()%16==0)==flag]
        if part:
            groups.append(dict(params=part,fused=flag,foreach=False))
    return torch.optim.AdamW(groups,lr=lr,weight_decay=weight_decay)
