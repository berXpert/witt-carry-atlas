"""Compact adapters for a frozen projection inside a Transformer."""
from operator import index

import torch
from torch import nn
from wittalgebra.observe import IOProjection


class InternalAdapter(nn.Module):
    """Correction to an internal affine map before the downstream normalization.

    Inputs are the features of the original affine map and its frozen output
    including any residual. The adapter acts on the same features, so the
    learned update can also be folded into a floating-point projection.
    """
    def __init__(self,features,width,rank,*,gain=1.,dtype=torch.float32):
        super().__init__()
        f,d,k = index(features),index(width),index(rank)
        if (not 0<k<=min(f,d) or dtype not in (torch.float32,torch.float64)
                or not 0<gain<float("inf")):
            raise ValueError("invalid adapter shape, dtype or gain")
        self.active = IOProjection(torch.randn(k,f,dtype=dtype)/f**.5,
                                   torch.zeros(d,k,dtype=dtype),torch.zeros(d,dtype=dtype))
        self.register_buffer("gain",torch.tensor(gain,dtype=dtype))
        if not self.gain.isfinite() or self.gain==0:
            raise ValueError("unrepresentable gain")

    def forward(self,x,residual):
        if (x.ndim<1 or x.size(-1)!=self.active.i or
                residual.shape!=(*x.shape[:-1],self.active.o)):
            raise ValueError("misaligned features or residual")
        return residual+self.gain*self.active(x)

    @torch.no_grad()
    def fold(self,weight,bias=None):
        """Return new floating weight [out,in] and bias. Leaves the base alone."""
        if (weight.shape!=(self.active.o,self.active.i) or
                not weight.is_floating_point() or
                (bias is not None and (bias.shape!=self.active.bias.shape or not bias.is_floating_point()))):
            raise ValueError("expected a compatible floating projection")
        update = self.gain*(self.active.up@self.active.down)
        delta = (self.gain*self.active.bias).to(weight)
        return weight+update.to(weight),delta if bias is None else bias.to(weight)+delta
