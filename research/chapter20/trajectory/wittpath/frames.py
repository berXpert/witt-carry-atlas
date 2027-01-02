"""Canonical AdamW coordinates and data-dependent execution scales."""
from contextlib import contextmanager
from copy import deepcopy
from dataclasses import dataclass
import math
from operator import index

import torch
from torch.nn import functional as F
from wittalgebra.observe import IOProjection


def rounded(x,bits):
    """Simulate symmetric signed per-row quantization in floating point."""
    bits = index(bits)
    if bits<2 or bits>16:
        raise ValueError("expected 2 to 16 bits")
    peak = x.abs().amax(-1,keepdim=True)
    q = 2**(bits-1)-1
    step = (peak/q).clamp_min(torch.finfo(x.dtype).tiny)
    return (x/step).round().clamp(-q,q)*step


class FramedProjection(IOProjection):
    """Always optimize canonical factors. Apply the frame inside the graph."""
    def __init__(self,source):
        if (not isinstance(source,IOProjection) or source.down is None or
                source.up.device.type!="cpu" or source.up.dtype not in (torch.float32,torch.float64)
                or source.down.dtype!=source.up.dtype or not len(source.down)):
            raise ValueError("requires nonempty CPU FP32/FP64 factors")
        super().__init__(source.down,source.up,source.bias,source.parts)
        for k in ("down","up","bias"):
            getattr(self,k).requires_grad_(getattr(source,k).requires_grad)
        self.register_buffer("scale",self.up.new_ones(len(self.down)))
        self.bits = None
        self.train(source.training)

    def forward(self,x,start=0,end=None):
        end = self.parts if end is None else end
        if not 0<=start<end<=self.parts:
            raise ValueError("invalid output slice")
        rows = slice(start*self.o,end*self.o)
        # Gradients flow through both products, before global gradient clipping.
        h = F.linear(x,self.down*self.scale.reciprocal()[:,None])
        if self.bits is not None:
            if torch.is_grad_enabled():
                raise RuntimeError("simulated quantization is for evaluation only")
            h = rounded(h,self.bits)
        return F.linear(h,self.up[rows]*self.scale,self.bias[rows])


def _layers(model):
    out = {k:m for k,m in model.named_modules() if isinstance(m,FramedProjection)}
    if not out:
        raise ValueError("no framed layers")
    return out


def _replace(model,source,build):
    result = deepcopy(model)
    if "" in source:
        return build(result)
    for k in source:
        parent,_,attr = k.rpartition(".")
        container = result.get_submodule(parent)
        setattr(container,attr,build(getattr(container,attr)))
    return result


def frame_model(model):
    """Return a separate model. Construct the optimizer on the returned copy."""
    layers = {k:m for k,m in model.named_modules() if type(m) is IOProjection and m.down is not None}
    if not layers:
        raise ValueError("no ordinary factorized IOProjection found")
    params = [id(p) for m in layers.values() for p in m.parameters()]
    if (len(params)!=len(set(params)) or
            sum(id(p) in set(params) for _,p in model.named_parameters(remove_duplicate=False))!=len(params)):
        raise ValueError("tied factors require explicit handling")
    return _replace(model,layers,FramedProjection)


def materialize(model,*,canonical=False):
    """Export ordinary IOProjection factors without any evaluation rounding."""
    def build(m):
        s = torch.ones_like(m.scale) if canonical else m.scale
        layer = IOProjection(m.down/s[:,None],m.up*s,m.bias,m.parts)
        for src,dst in zip(m.parameters(),layer.parameters()):
            dst.requires_grad_(src.requires_grad)
        return layer.train(m.training)
    return _replace(model,_layers(model),build)


def scales(model):
    return {k:m.scale.detach().clone() for k,m in _layers(model).items()}


@torch.no_grad()
def install_(model,values):
    """Install scales between complete steps. Never edit weights or moments."""
    layers = _layers(model)
    if set(values)!=set(layers):
        raise ValueError("layer names differ")
    converted = {}
    for k,m in layers.items():
        v = torch.as_tensor(values[k],device="cpu",dtype=m.up.dtype)
        if (v.shape!=m.scale.shape or not torch.isfinite(v).all() or
                v.min()<1/256 or v.max()>256):
            raise ValueError("expected one finite scale in [1/256,256] per coordinate")
        converted[k] = v
    for k,m in layers.items():
        m.scale.copy_(converted[k])
    return model


@contextmanager
def simulate(model,bits=4,*,values=None):
    """Temporarily round only the bottleneck activation of every factor pair."""
    if bits is not None and not 2<=index(bits)<=16:
        raise ValueError("invalid precision")
    layers = _layers(model)
    prior = {k:m.bits for k,m in layers.items()}
    old = scales(model) if values is not None else None
    if old is not None:
        install_(model,values)
    try:
        for m in layers.values():
            m.bits = bits
        with torch.no_grad():
            yield model
    finally:
        for k,m in layers.items():
            m.bits = prior[k]
        if old is not None:
            install_(model,old)


@dataclass(frozen=True)
class PathChoice:
    values: dict
    methods: dict
    errors: dict
    horizons: tuple
    bits: int


def _candidates(z,u,limit,dyadic):
    # Match the RMS or observed peak of channels, or trade amplitude against
    # the norm of each output column. Uniform shifts are redundant.
    rms = z.square().mean(0).sqrt()
    peak = z.abs().amax(0)
    col = u.norm(dim=0)
    def center(x):
        y = x.clamp_min(1e-20).log2()
        return y-y.mean()
    candidates = {"identity":torch.ones_like(rms)}
    a,b,c = center(rms),center(peak),center(col)
    for name,v in (("rms",a),("peak",b),("half",.5*a),("mixed",.5*(a-c)),
                   ("column",-c),("soft",.5*b)):
        v = v.clamp(-limit,limit)
        candidates[name] = torch.exp2(v.round() if dyadic else v)
    return candidates


@torch.no_grad()
def _snapshot(model,probe,rows):
    layers = _layers(model)
    data = {}
    handles = []
    def hook(k):
        def capture(m,args):
            if k in data:
                raise ValueError("expected exactly one call per layer in the probe")
            x = args[0].reshape(-1,m.i)
            if not len(x):
                raise ValueError("empty probe")
            idx = torch.linspace(0,len(x)-1,min(rows,len(x))).long()
            data[k] = F.linear(x.index_select(0,idx),m.down),m.up.detach().clone()
        return capture
    try:
        for k,m in layers.items():
            handles.append(m.register_forward_pre_hook(hook(k)))
        probe(model)
    finally:
        for h in handles:
            h.remove()
    if set(data)!=set(layers):
        raise ValueError("probe did not visit all layers")
    return data

def discover(model,probe,*,optimizer=None,advance=None,horizons=(0,),bits=4,
             rows=64,limit=4,dyadic=True):
    """Search per layer over training-only trajectories on a private copy.

    probe(copy) visits every factor pair once. advance(copy, opt_copy, j)
    takes one full step on auxiliary training data for j=1..max(horizons).
    Use deterministic, side-effect-free callbacks with pre-drawn batches.
    The final decision minimizes summed squared projection error across
    the selected snapshots. No live optimizer or training parameter is edited.
    """
    horizons = tuple(index(j) for j in horizons)
    rows,limit,bits = index(rows),index(limit),index(bits)
    if (not horizons or horizons[0]!=0 or tuple(sorted(set(horizons)))!=horizons
            or rows<1 or not 1<=limit<=8 or not 2<=bits<=16):
        raise ValueError("invalid horizons, rows, limit or bits")
    if horizons[-1]:
        if optimizer is None or not callable(advance):
            raise ValueError("supply optimizer and advance for future steps")
        params = {id(p) for p in model.parameters()}
        if any(id(p) not in params for g in optimizer.param_groups for p in g["params"]):
            raise ValueError("optimizer belongs to another model")
    _layers(model)
    with torch.random.fork_rng(devices=[]):
        trial,opt = deepcopy((model,optimizer if horizons[-1] else None))
        for m in _layers(trial).values():
            m.bits = None
        candidates,errors = {},{}
        for j in range(horizons[-1]+1):
            if j:
                advance(trial,opt,j)
            if j not in horizons:
                continue
            data = _snapshot(trial,probe,rows)
            with torch.no_grad():
                for k,(z,u) in data.items():
                    if not j:
                        candidates[k] = _candidates(z,u,limit,dyadic)
                        errors[k] = {name:0. for name in candidates[k]}
                    grid = torch.stack(list(candidates[k].values()))[:,None,:]
                    residual = rounded(z[None,:,:]/grid,bits)*grid-z
                    costs = F.linear(residual,u).square().sum((1,2))
                    if not torch.isfinite(costs).all():
                        raise ValueError("nonfinite projection error")
                    for name,value in zip(errors[k],costs.tolist()):
                        errors[k][name] += value
    methods = {k:min(table,key=table.get) for k,table in errors.items()}
    values = {k:candidates[k][name] for k,name in methods.items()}
    return PathChoice(values,methods,errors,horizons,bits)
