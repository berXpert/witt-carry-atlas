"""Weight-only rounding diagnostics for implicit factor pairs."""
from operator import index

import torch
from wittalgebra.observe import IOProjection


def _inner(u,d,v,e):
    # <UD, VE>_F via two rank-by-rank products.
    return ((u.T@v)*(d@e.T)).sum()


def _round(w,limit):
    scale = (w.abs().amax(1,keepdim=True)/limit).clamp_min(torch.finfo(w.dtype).tiny)
    q = (w/scale).round().clamp(-limit,limit)
    return q.double()*scale.double()


@torch.no_grad()
def packed_weight_error(layer,*,weight_bits=4):
    """Frobenius norms of UD and the change due to weight rounding alone.

    The dot products use float64 with real-valued scale multiplication.
    Neither complete input-output operator is constructed. Activations,
    intercepts and deployment arithmetic rounding are excluded.
    """
    if (type(layer) is not IOProjection or layer.down is None or layer.parts!=1 or
            any(p.dtype!=torch.float32 or p.device.type!="cpu" or not p.isfinite().all()
                for p in (layer.down,layer.up))):
        raise ValueError("expected a finite CPU FP32 factor pair")
    bits = index(weight_bits)
    if bits not in (4,8):
        raise ValueError("expected four or eight bits")
    limit = (1<<(bits-1))-1
    u,d = layer.up.double(),layer.down.double()
    v,e = _round(layer.up,limit),_round(layer.down,limit)
    # UD - VE = (U-V)D + V(D-E). Form the small changes first.
    a,b = u-v,d-e
    sq = _inner(a,d,a,d)+_inner(v,b,v,b)+2*_inner(a,d,v,b)
    return float(_inner(u,d,u,d).clamp_min(0).sqrt()),float(sq.clamp_min(0).sqrt())
