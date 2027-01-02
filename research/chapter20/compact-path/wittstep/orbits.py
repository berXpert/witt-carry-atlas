"""Lossless in real arithmetic for exact signed copies in affine factor pairs."""
from collections import Counter
from copy import deepcopy
from dataclasses import dataclass
import math

import torch
from torch import nn
from torch.nn import functional as F
from wittalgebra.observe import IOProjection


@dataclass(frozen=True)
class OrbitMap:
    """Original coordinate j equals signs[j] times its representative."""
    representatives: tuple
    groups: tuple
    signs: tuple

    @property
    def removed(self):
        return len(self.groups)-len(self.representatives)

    @property
    def counts(self):
        totals = Counter(self.groups)
        return tuple(totals[k] for k in range(len(totals)))


def _check(optimizer):
    if optimizer is not None and type(optimizer) is not torch.optim.AdamW:
        raise ValueError("supply ordinary AdamW, or omit it at a fresh restart")


@torch.no_grad()
def find_orbits(layer,optimizer=None):
    """Group exact simultaneous signed copies, including existing AdamW moments."""
    _check(optimizer)
    if type(layer) is not IOProjection or layer.down is None or not len(layer.down):
        raise ValueError("expected an ordinary nonempty factorized IOProjection")
    d,u = layer.down,layer.up
    if (d.device.type!="cpu" or u.device.type!="cpu" or
            d.dtype!=u.dtype or d.dtype not in (torch.float32,torch.float64)):
        raise ValueError("expected CPU float32 or float64 factors")
    signed = [d,u.T]
    even = []
    if optimizer is not None:
        for p in (d,u):
            state = optimizer.state.get(p,{})
            if not state:
                continue
            keys = {"step","exp_avg","exp_avg_sq"}
            if not keys<=set(state)<=keys|{"max_exp_avg_sq"}:
                raise ValueError("unsupported optimizer state")
            for k,value in state.items():
                if k=="step":
                    continue
                if (value.shape!=p.shape or value.dtype!=p.dtype or
                        value.device!=p.device):
                    raise ValueError("unsupported moment matrix")
                (signed if k=="exp_avg" else even).append(value if p is d else value.T)

    # The largest absolute element (first on ties) has positive canonical sign.
    # Byte equality on finite, same-dtype rows is exact after removing signed zero.
    a = torch.cat(signed,dim=1)
    if not a.size(1):
        raise ValueError("empty coordinate")
    pivot = a.gather(1,a.abs().argmax(1,keepdim=True))
    direction = torch.where(pivot<0,-1,1)
    rows = torch.cat([a*direction,*even],dim=1)
    if not rows.isfinite().all():
        raise ValueError("nonfinite weights or moments")
    rows.masked_fill_(rows==0,0.)
    orientation = direction.flatten().tolist()
    table,reps,groups,signs = {},[],[],[]
    for j,row in enumerate(rows.numpy()):
        label = table.setdefault(row.tobytes(),len(reps))
        if label==len(reps):
            reps.append(j)
        groups.append(label)
        signs.append(orientation[j]*orientation[reps[label]])
    return OrbitMap(tuple(reps),tuple(groups),tuple(signs))


class _Ordered(torch.autograd.Function):
    """Keep the original contracted rank in the two sums that cross orbits.

    All other factor matmuls use representatives. First-order training only.
    """
    @staticmethod
    def forward(ctx,x,d,u,b,count,index,sign):
        h = F.linear(x,d)
        ctx.save_for_backward(x,d,u,h,count,index,sign)
        return F.linear(h.index_select(-1,index)*sign,u.index_select(1,index)*sign,b)

    @staticmethod
    @torch.autograd.function.once_differentiable
    def backward(ctx,grad):
        x,d,u,h,count,index,sign = ctx.saved_tensors
        g = grad.reshape(-1,grad.size(-1))
        # Each logical copy of h has the same gradient up to sign.
        gh = g@u
        dx = None
        if ctx.needs_input_grad[0]:
            gx = (gh.index_select(1,index)*sign)@(d.index_select(0,index)*sign[:,None])
            dx = gx.reshape_as(x)
        dd = (gh.T@x.reshape(-1,x.size(-1)))*count[:,None]
        du = (g.T@h.reshape(-1,h.size(-1)))*count
        return dx,dd,du,g.sum(0),None,None,None


class OrbitProjection(nn.Module):
    """One ordinary trainable pair per orbit. Use orbit_clip_ after backward."""
    def __init__(self,layer,plan,ordered):
        super().__init__()
        self.ordered = ordered
        self.i,self.o,self.parts = layer.i,layer.o,layer.parts
        idx = torch.tensor(plan.representatives)
        self.down = nn.Parameter(layer.down[idx],requires_grad=layer.down.requires_grad)
        self.up = nn.Parameter(layer.up[:,idx].contiguous(),requires_grad=layer.up.requires_grad)
        self.bias = layer.bias
        self.register_buffer("count",self.down.new_tensor(plan.counts))
        self.register_buffer("group",torch.tensor(plan.groups))
        self.register_buffer("sign",self.down.new_tensor(plan.signs))
        self.train(layer.training)

    def forward(self,x,start=0,end=None):
        end = self.parts if end is None else end
        if not 0<=start<end<=self.parts:
            raise ValueError("invalid output slice")
        rows = slice(start*self.o,end*self.o)
        if self.ordered:
            return _Ordered.apply(x,self.down,self.up[rows],self.bias[rows],
                                  self.count,self.group,self.sign)
        h = F.linear(x,self.down)
        return F.linear(h*self.count,self.up[rows],self.bias[rows])


def _remap(model,optimizer,expand,ordered=False):
    _check(optimizer)
    if any(p.grad is not None for p in model.parameters()):
        raise ValueError("clear all gradients with set_to_none=True first")
    if any(isinstance(m,OrbitProjection) for m in model.modules()) and not expand:
        raise ValueError("expand existing orbits before folding again")
    kind = OrbitProjection if expand else IOProjection
    layers = {n:m for n,m in model.named_modules() if type(m) is kind and m.down is not None}
    if not layers:
        raise ValueError("no eligible factorized layers")
    occurrence = Counter(id(p) for _,p in model.named_parameters(remove_duplicate=False))
    if any(occurrence[id(p)]!=1 for m in layers.values() for p in m.parameters()):
        raise ValueError("tied parameters are unsupported")
    if optimizer is not None:
        params = {id(p) for g in optimizer.param_groups for p in g["params"]}
        if (not params<=set(occurrence) or
            any(p.requires_grad and id(p) not in params for m in layers.values() for p in (m.down,m.up))):
            raise ValueError("optimizer does not match the factorized model")
    plans = {} if expand else {k:find_orbits(m,optimizer) for k,m in layers.items()}
    model,optimizer = deepcopy((model,optimizer))
    changes = {}
    for name in layers:
        m = model.get_submodule(name)
        if expand:
            idx,sign = m.group,m.sign
            other = IOProjection(m.down[idx]*sign[:,None],m.up[:,idx]*sign,m.bias,m.parts)
            other.bias = m.bias
            other.down.requires_grad_(m.down.requires_grad)
            other.up.requires_grad_(m.up.requires_grad)
            other.train(m.training)
        else:
            if not plans[name].removed:
                continue
            idx = torch.tensor(plans[name].representatives)
            other = OrbitProjection(m,plans[name],ordered)
        for old,new,axis in ((m.down,other.down,0),(m.up,other.up,1)):
            changes[old] = new
            if optimizer is not None and old in optimizer.state:
                state = optimizer.state.pop(old)
                for k,v in state.items():
                    if k=="step":
                        continue
                    take = v.index_select(axis,idx)
                    if expand and k=="exp_avg":
                        take.mul_(sign if axis else sign[:,None])
                    state[k] = take
                optimizer.state[new] = state
        if name:
            parent,_,attr = name.rpartition(".")
            setattr(model.get_submodule(parent),attr,other)
        else:
            model = other
    if optimizer is not None:
        for group in optimizer.param_groups:
            group["params"] = [changes.get(p,p) for p in group["params"]]
    return model,optimizer,plans


@torch.no_grad()
def fold_orbits(model,optimizer=None,*,ordered=False):
    """Copy and reduce signed duplicate coordinates. Return model, AdamW or None, plans.

    Use immediately after zero_grad(set_to_none=True) or before training.
    Omit optimizer only if starting fresh. The caller must already want
    independent, permutation-symmetric per-coordinate AdamW updates.
    ordered=True keeps the original rank summation widths at extra cost.
    This option supports first-order training only.
    """
    return _remap(model,optimizer,False,ordered)


@torch.no_grad()
def expand_orbits(model,optimizer=None):
    """Copy, expand representative factors and restore their signs and moment history."""
    return _remap(model,optimizer,True)[:2]


@torch.no_grad()
def orbit_clip_(model,max_norm=math.inf):
    """Convert accumulated gradients into per-copy gradients and clip the logical model.

    Call exactly once after all backward calls of the update, just before
    AdamW.step(). Required even without clipping. Returns the pre-clip norm
    of the uncompressed model. Assumes gradients arise from projection outputs.
    """
    if not max_norm>=0:
        raise ValueError("max_norm must be nonnegative")
    multiplicity,restore = {},{}
    for m in model.modules():
        if isinstance(m,OrbitProjection):
            multiplicity[m.down] = m.count[:,None]
            multiplicity[m.up] = m.count
            if m.ordered:
                restore[m.down] = 0,m.group
                restore[m.up] = 1,m.group
    norms,grads = [],[]
    for p in model.parameters():
        g = p.grad
        if g is None:
            continue
        if g.layout!=torch.strided or g.device.type!="cpu":
            raise ValueError("expected dense CPU gradients")
        count = multiplicity.get(p)
        if p in restore:
            axis,idx = restore[p]
            logical = (g/count).index_select(axis,idx)
        else:
            logical = g if count is None else g/count.sqrt()
        norms.append(torch.linalg.vector_norm(logical))
        grads.append((g,count))
    if not grads:
        raise ValueError("no gradients")
    total = torch.linalg.vector_norm(torch.stack(norms))
    if not torch.isfinite(total):
        raise ValueError("nonfinite gradient norm")
    coeff = (max_norm/(total+1e-6)).clamp(max=1.)
    for g,count in grads:
        if count is not None:
            g.div_(count)
        g.mul_(coeff)
    return total
