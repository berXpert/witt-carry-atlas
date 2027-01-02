"""Signed four-bit storage for the activations between two factors."""
from dataclasses import dataclass

import torch
from torch.nn import functional as F


@dataclass(frozen=True)
class Packed4:
    codes: torch.Tensor
    step: torch.Tensor
    width: int

    @property
    def nbytes(self):
        """Tensor payload in bytes. Excludes Python and allocator overhead."""
        return self.codes.numel()+self.step.numel()*self.step.element_size()

    def unpack(self):
        z = torch.stack((self.codes & 15,self.codes >> 4),dim=-1).flatten(-2)
        return (z[...,:self.width].to(self.step.dtype)-7)*self.step


@torch.no_grad()
def pack4(x):
    """Store two codes per byte plus one row scale. No integer matmul implied."""
    if (not x.ndim or x.numel()==0 or x.dtype not in (torch.float32,torch.float64)
            or not torch.isfinite(x).all()):
        raise ValueError("expected finite nonempty FP32/FP64 rows")
    step = (x.abs().amax(-1,keepdim=True)/7).clamp_min(torch.finfo(x.dtype).tiny)
    q = ((x/step).round().clamp(-7,7)+7).to(torch.uint8)
    if x.size(-1)%2:
        q = F.pad(q,(0,1),value=7)
    return Packed4(q[...,::2] | (q[...,1::2]<<4),step,x.size(-1))
