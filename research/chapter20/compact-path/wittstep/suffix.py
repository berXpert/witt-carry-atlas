"""Compute only supervised positions in pointwise tails of causal models."""
from contextlib import contextmanager
from operator import index

import torch
from torch import nn
from torch.nn import functional as F
from wittalgebra.observe import IOProjection


class _AddBias(torch.autograd.Function):
    @staticmethod
    def forward(ctx,x,b,n):
        ctx.gap = n-x.size(1)
        return x+b

    @staticmethod
    def backward(ctx,g):
        padded = F.pad(g,(0,0,ctx.gap,0)).flatten(0,1)
        return g,padded.sum(0),None


class _Rows(torch.autograd.Function):
    @staticmethod
    def forward(ctx,x,w,b,length):
        ctx.save_for_backward(x,w)
        ctx.length,ctx.bias = length,b is not None
        return F.linear(x,w,b)

    @staticmethod
    def backward(ctx,g):
        x,w = ctx.saved_tensors
        gap = ctx.length-x.size(1)
        dx = g.flatten(0,1).mm(w).view_as(x) if ctx.needs_input_grad[0] else None
        dw = db = None
        if ctx.needs_input_grad[1] or ctx.bias and ctx.needs_input_grad[2]:
            # Keep the dense reduction length and order even though the
            # omitted positions have no adjoint. Only dw needs the input.
            dy = F.pad(g,(0,0,gap,0)).flatten(0,1)
            if ctx.needs_input_grad[1]:
                dw = dy.T@F.pad(x,(0,0,gap,0)).flatten(0,1)
            if ctx.bias and ctx.needs_input_grad[2]:
                db = dy.sum(0)
        return dx,dw,db,None


def _linear(x,w,b,length,stable):
    if stable=="bias" and torch.is_grad_enabled():
        z = F.linear(x,w)
        return z if b is None else _AddBias.apply(z,b,length)
    if stable and torch.is_grad_enabled():
        return _Rows.apply(x,w,b,length)
    return F.linear(x,w,b)


def _affine(m,x,length,stable):
    from nanochat.gpt import Linear
    if type(m) in (nn.Linear,Linear):
        if x.dtype!=m.weight.dtype or (type(m) is Linear and m.bias is not None):
            raise TypeError('expected matching dense dtypes and a bias-free nanochat.Linear')
        return _linear(x,m.weight,m.bias,length,stable)
    if type(m) is IOProjection and m.parts==1:
        if m.down is not None:
            x = _linear(x,m.down,None,length,stable)
        return _linear(x,m.up,m.bias,length,stable)
    raise TypeError("expected a plain dense or factorized projection")


class _Pointwise(nn.Module):
    def __init__(self,original,span,stable,head):
        super().__init__()
        self.original,self.span,self.stable,self.head = original,span,stable,head

    def forward(self,x):
        n = x.size(1)
        z = x[:,-self.span:].contiguous()
        if self.head=='projection':
            return F.pad(_affine(self.original,z,n,self.stable),(0,0,n-self.span,0))
        if self.head:
            return _affine(self.original,z,n,self.stable)
        z = _affine(self.original.c_fc,z,n,self.stable)
        z = F.relu(z).square()
        z = _affine(self.original.c_proj,z,n,self.stable)
        return F.pad(z,(0,0,n-self.span,0))


@contextmanager
def _tail(model,span,stable,mlp,head,proj):
    block = model.transformer.h[-1]
    net,readout = block.mlp,model.lm_head
    projection = block.attn.c_proj
    try:
        if proj:
            block.attn.c_proj = _Pointwise(projection,span,stable,"projection")
        if mlp:
            block.mlp = _Pointwise(net,span,stable,False)
        if head:
            model.lm_head = _Pointwise(readout,span,stable,True)
        yield
    finally:
        block.mlp,model.lm_head,block.attn.c_proj = net,readout,projection


def suffix_logits(model,ids,span,*,stable=True,mlp=True,head=True,proj=True):
    """Last span logits on the pinned nanochat GPT. No cache, hooks or concurrent calls.

    Never prune an earlier attention dependency. The last MLP and output
    head have no subsequent mixing between tokens. During this forward
    only, substitute the pointwise modules that use the original parameters.
    stable=True restores zero rows in parameter reductions. This can preserve
    rounding on the measured CPU shapes. No cross-backend guarantee.
    False shortens reductions too. 'bias' restores only bias reductions.
    """
    if stable not in (True,False,"bias"):
        raise ValueError("specify full, bias-only or compact reduction")
    span = index(span)
    if ids.ndim!=2 or not 0<span<=ids.size(1):
        raise ValueError("expected token ids [batch,time] and a valid suffix")
    if span==ids.size(1):
        return model(ids)
    from nanochat.gpt import GPT,Block,MLP,CausalSelfAttention
    if type(model) is not GPT:
        raise TypeError("requires the pinned nanochat GPT")
    last = model.transformer.h[-1]
    if (type(last) is not Block or type(last.mlp) is not MLP or
            type(last.attn) is not CausalSelfAttention):
        raise TypeError("unsupported final block")
    with _tail(model,span,stable,mlp,head,proj):
        return model(ids)[:,-span:]
