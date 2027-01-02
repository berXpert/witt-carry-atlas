"""Integer forward passes with full precision master factors and gradients."""
from contextlib import contextmanager
from types import MethodType

import torch
from torch.nn import functional as F
from wittalgebra.observe import IOProjection
from wittstep.native import NativeProjection


class _Surrogate(torch.autograd.Function):
    @staticmethod
    def forward(ctx,x,d,u,b,layer,bits,hidden_bits):
        ctx.save_for_backward(x,d,u)
        return NativeProjection(layer,weight_bits=bits,hidden_bits=hidden_bits)(x)

    @staticmethod
    def backward(ctx,grad):
        # Use the full local Jacobian at master weights as a surrogate.
        x,d,u = ctx.saved_tensors
        g = grad.reshape(-1,len(u))
        a = x.reshape(-1,d.size(1))
        z = F.linear(a,d)
        gz = g@u
        dx = (gz@d).reshape_as(x) if ctx.needs_input_grad[0] else None
        return dx,gz.T@a,g.T@z,g.sum(0),None,None,None


def integer_forward(layer,x,*,weight_bits=8,hidden_bits=8):
    """Apply an unsliced IOProjection using integer dots in the primal.

    Use finite FP32 CPU masters. Backpropagation applies the unrounded local
    affine pair's Jacobian to the incoming adjoint. Every call repacks the
    current master weights. Optimizer state is owned by the caller.
    """
    if type(layer) is not IOProjection or layer.down is None or layer.parts!=1:
        raise ValueError("expected an unsliced two-factor IOProjection")
    return _Surrogate.apply(x,layer.down,layer.up,layer.bias,layer,weight_bits,hidden_bits)


@contextmanager
def integer_training(model,*,weight_bits=8,hidden_bits=8,select=None):
    """Temporarily switch selected forward methods while keeping parameters.

    select(name, layer) can restrict conversion to particular factor pairs.
    Use one context at a time on an unshared model. Scope includes any
    recomputation, e.g. through activation checkpointing. Save state_dict
    normally. Native inference deployment uses wittstep.native.native_model.
    """
    if weight_bits not in (4,8) or hidden_bits not in (4,8):
        raise ValueError("expected four or eight bits")
    chosen = {}
    for name,m in model.named_modules():
        if type(m) is IOProjection and m.parts==1 and m.down is not None:
            if select is None or select(name,m):
                if "forward" in vars(m):
                    raise ValueError("projection forward already overridden")
                chosen[name] = m
    if not chosen:
        raise ValueError("found no eligible projections")

    def forward(layer,x,start=0,end=None):
        if start!=0 or end not in (None,1):
            raise ValueError("invalid slice")
        return integer_forward(layer,x,weight_bits=weight_bits,hidden_bits=hidden_bits)

    installed = []
    try:
        for m in chosen.values():
            m.forward = MethodType(forward,m)
            installed.append(m)
        yield tuple(chosen)
    finally:
        for m in installed:
            del m.forward
