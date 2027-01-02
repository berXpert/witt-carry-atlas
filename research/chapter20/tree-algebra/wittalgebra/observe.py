"""Learn affine projection replacements by observing their inputs and outputs."""
from contextlib import contextmanager
from dataclasses import dataclass
from functools import reduce
import math
from operator import index

import numpy as np
import torch
from torch import nn
from torch.nn import functional as F


class IOMoments:
    """Streaming sufficient statistics for affine regression, stored on CPU.

    No raw activation rows, module references, or parameter values are kept.
    Memory scales as input width squared plus input times output width.
    """

    def __init__(self):
        self.count = 0

    @torch.no_grad()
    def add(self,x,y):
        if (not torch.is_tensor(x) or not torch.is_tensor(y) or x.ndim<1 or
                x.shape[:-1]!=y.shape[:-1] or min(x.numel(),y.numel())==0 or
                not x.is_floating_point() or not y.is_floating_point()):
            raise ValueError("expected nonempty floating tensors with matching leading axes")
        x,y = [a.detach().reshape(-1,a.size(-1)).cpu().double() for a in (x,y)]
        if not (torch.isfinite(x).all() and torch.isfinite(y).all()):
            raise ValueError("nonfinite activation")
        mx,my = x.mean(0),y.mean(0)
        x,y = x-mx,y-my
        xx,xy,yy = x.T@x,x.T@y,y.square().sum()
        if self.count:
            if xy.shape!=self.xy.shape:
                raise ValueError("inconsistent projection widths")
            dx,dy = mx-self.mx,my-self.my
            frac = len(x)/(self.count+len(x))
            weight = frac*self.count
            self.xx += xx+weight*torch.outer(dx,dx)
            self.xy += xy+weight*torch.outer(dx,dy)
            self.yy += yy+weight*dy.square().sum()
            self.mx += frac*dx
            self.my += frac*dy
        else:
            self.xx,self.xy,self.yy = xx,xy,yy
            self.mx,self.my = mx,my
        self.count += len(x)
        return self

    def fit(self,*,ridge=1e-6):
        """Solve one path for every possible nonzero rank.

        Ridge is relative to the mean centered input energy per channel.
        The unpenalized intercept exactly matches the observed output mean.
        """
        if self.count<2 or not math.isfinite(ridge) or ridge<=0:
            raise ValueError("need at least two rows and positive finite ridge")
        scale = self.xx.diag().mean()
        if not scale>0:
            raise ValueError("no observed input variation")
        lower = torch.linalg.cholesky(self.xx+torch.eye(len(self.mx),dtype=torch.float64)*scale*ridge)
        cross = torch.linalg.solve_triangular(lower,self.xy,upper=False)
        u,s,vt = torch.linalg.svd(cross,full_matrices=False)
        root = s.sqrt()
        down = torch.linalg.solve_triangular(lower.T,u*root,upper=True).T
        up = vt.T*root
        return RegressionPath(down,up,self.mx.clone(),self.my.clone(),
                              s.square()/self.count,float(self.yy/self.count))


@dataclass(frozen=True)
class RegressionPath:
    """Nested affine models with per-component reductions in regularized error."""
    down: torch.Tensor
    up: torch.Tensor
    mx: torch.Tensor
    my: torch.Tensor
    gains: torch.Tensor
    energy: float

    @property
    def cost(self):
        return self.mx.numel()+self.my.numel()

    def project(self,rank,*,parts=1,dtype=torch.float32,device="cpu",dense=False):
        """Make an independent trainable module. Dense folds both factors."""
        rank,parts = index(rank),index(parts)
        if not 1<=rank<=len(self.gains) or parts<1 or len(self.my)%parts:
            raise ValueError("invalid rank or part count")
        if not dtype.is_floating_point:
            raise ValueError("use a floating storage type")
        a,b = self.down[:rank],self.up[:,:rank]
        bias = self.my-b@(a@self.mx)
        if dense:
            a,b = None,b@a
        return IOProjection(a,b,bias,parts).to(device=device,dtype=dtype)


class IOProjection(nn.Module):
    """Factorized or folded affine map supporting optional stacked-output slices."""
    def __init__(self,down,up,bias,parts=1):
        super().__init__()
        parts = index(parts)
        if (up.ndim!=2 or parts<1 or len(up)%parts or bias.shape!=(len(up),)
                or (down is not None and (down.ndim!=2 or len(down)!=up.size(1)))):
            raise ValueError("invalid factor, bias or part shape")
        self.parts,self.o = parts,len(up)//parts
        self.i = up.size(1) if down is None else down.size(1)
        self.down = None if down is None else nn.Parameter(down.detach().contiguous().clone())
        self.up = nn.Parameter(up.detach().contiguous().clone())
        self.bias = nn.Parameter(bias.detach().clone())

    def forward(self,x,start=0,end=None):
        end = self.parts if end is None else end
        if not 0<=start<end<=self.parts:
            raise ValueError("invalid output slice")
        rows = slice(start*self.o,end*self.o)
        z = x if self.down is None else F.linear(x,self.down)
        return F.linear(z,self.up[rows],self.bias[rows])


@contextmanager
def capture_io(modules):
    """Observe a mapping from names to modules over a forward-pass scope.

    Each module accepts input x and may take start/end output-part indices,
    as in wittrank's QKV layer. Segments have distinct input distributions,
    so accumulate them separately. Keys are (name, start, end), with None
    for an omitted end. Remove hooks even on failed inference.
    """
    moments,handles = {},[]
    def hook(name):
        def update(layer,args,kwargs,out):
            x = args[0] if args else kwargs.get("input",kwargs.get("x"))
            start = args[1] if len(args)>1 else kwargs.get("start",0)
            end = args[2] if len(args)>2 else kwargs.get("end")
            key = name,index(start),None if end is None else index(end)
            moments.setdefault(key,IOMoments()).add(x,out)
        return update
    try:
        for name,module in modules.items():
            handles.append(module.register_forward_hook(hook(name),with_kwargs=True))
        yield moments
    finally:
        for h in handles:
            h.remove()


def allocate_ranks(paths,budget,*,losses=None):
    """Minimize additive predicted loss under a scalar parameter budget.

    Include all fitted intercepts in the budget. Optionally give each key a
    dict mapping candidate positive ranks to empirical costs (e.g. logit KL).
    Default objective uses centered regularized error in activation units.
    """
    if not paths or (losses is not None and set(paths)!=set(losses)):
        raise ValueError("provide paths and matching loss keys")
    budget = index(budget)-sum(len(p.my) for p in paths.values())
    unit = reduce(math.gcd,(p.cost for p in paths.values()))
    if budget<sum(p.cost for p in paths.values()):
        raise ValueError("budget cannot afford one factor pair and bias per map")
    cap = min(budget,sum(p.cost*len(p.gains) for p in paths.values()))//unit
    values = np.full(cap+1,np.inf)
    values[0] = 0.
    policy = {}
    for key,p in paths.items():
        opts = losses[key] if losses is not None else dict(
            enumerate((p.energy-p.gains.cumsum(0)).tolist(),1))
        best = np.full_like(values,np.inf)
        choices = np.zeros(len(values),dtype=np.int64)
        for r,error in opts.items():
            r = index(r)
            if not 1<=r<=len(p.gains) or not math.isfinite(error):
                raise ValueError("invalid candidate rank or loss")
            c = p.cost*r//unit
            if c>cap:
                continue
            candidate = values[:-c]+error
            take = candidate<best[c:]
            choices[c:][take] = r
            np.minimum(best[c:],candidate,out=best[c:])
        values = best
        policy[key] = choices
    i = int(values.argmin())
    if not np.isfinite(values[i]):
        raise ValueError("no feasible rank allocation")
    result = {}
    for key,p in reversed(list(paths.items())):
        rank = int(policy[key][i])
        result[key] = rank
        i -= p.cost*rank//unit
    return {k:result[k] for k in paths}


class _Segments(nn.Module):
    """Different input regressions for query versus key/value slice calls."""
    def __init__(self,segments):
        super().__init__()
        self.maps = nn.ModuleList(segments)
        self.i,self.o = segments[0].i,segments[0].o
        self.parts = sum(m.parts for m in segments)
        if any((m.i,m.o)!=(self.i,self.o) for m in segments):
            raise ValueError("slices disagree on widths")

    def forward(self,x,start=0,end=None):
        end = self.parts if end is None else end
        if not 0<=start<end<=self.parts:
            raise ValueError("invalid output slice")
        out = []
        pos = 0
        for m in self.maps:
            lo,hi = max(start-pos,0),min(end-pos,m.parts)
            if lo<hi:
                out.append(m(x,lo,hi))
            pos += m.parts
        return out[0] if len(out)==1 else torch.cat(out,-1)


def project_layers(paths,ranks,*,parts=None,**options):
    """Create replacements by module name from a complete, disjoint slice cover.

    Set parts[name] to the total number of equal output parts (default one).
    Any other options go to RegressionPath.project, e.g. device or dtype.
    """
    if not paths or set(ranks)!=set(paths):
        raise ValueError("provide matching paths and ranks")
    parts = {} if parts is None else parts
    result = {}
    for name in dict.fromkeys(k[0] for k in paths):
        count = index(parts.get(name,1))
        layers = []
        pos = 0
        for k in sorted((k for k in paths if k[0]==name),key=lambda k:k[1]):
            stop = count if k[2] is None else k[2]
            if k[1]!=pos or stop<=pos or stop>count:
                raise ValueError("observed slices must partition each module's output")
            layers.append(paths[k].project(ranks[k],parts=stop-pos,**options))
            pos = stop
        if pos!=count:
            raise ValueError("incomplete output coverage")
        result[name] = layers[0] if len(layers)==1 else _Segments(layers)
    return result


def projection_layout(module):
    """Return a small companion to state_dict for load_projection."""
    if isinstance(module,IOProjection):
        return [module.parts]
    if isinstance(module,_Segments):
        return [m.parts for m in module.maps]
    raise TypeError("expected a fitted projection")


def load_projection(state,layout):
    """Reconstruct one learned map from its state_dict and output-part counts."""
    if not layout:
        raise ValueError("empty projection layout")
    layers = []
    for i,parts in enumerate(layout):
        prefix = "" if len(layout)==1 else f"maps.{i}."
        layers.append(IOProjection(state.get(prefix+"down"),state[prefix+"up"],
                                   state[prefix+"bias"],parts))
    module = layers[0] if len(layers)==1 else _Segments(layers)
    module.load_state_dict(state)
    return module


@torch.no_grad()
def sensitivity_costs(modules,paths,evaluate,*,parts=None,ranks=None,**options):
    """Measure one-segment-at-a-time costs by overriding selected outputs.

    evaluate() must replay the same inputs and return a finite scalar cost
    such as divergence from reference logits. Each trial runs the original
    module plus a replacement hook for its output. All other observed
    segments in that module use their full-rank regressions. The measured
    costs can be passed directly to allocate_ranks. Keep evaluation in
    deterministic inference mode without other forward hooks or caches.
    """
    if not paths or {k[0] for k in paths}!=set(modules):
        raise ValueError("module and observation names must match")
    if ranks is not None and set(ranks)!=set(paths):
        raise ValueError("provide candidate ranks per observed segment")
    costs = {}
    for key,p in paths.items():
        name = key[0]
        group = {k:v for k,v in paths.items() if k[0]==name}
        choices = (range(1,len(p.gains)+1) if ranks is None else ranks[key])
        costs[key] = {}
        for r in choices:
            local = {k:(r if k==key else len(v.gains)) for k,v in group.items()}
            candidate = project_layers(group,local,parts=parts,**options)[name]
            hit = False
            def override(layer,args,kwargs,out):
                nonlocal hit
                x = args[0] if args else kwargs.get("input",kwargs.get("x"))
                start = args[1] if len(args)>1 else kwargs.get("start",0)
                end = args[2] if len(args)>2 else kwargs.get("end")
                hit |= (start,end)==key[1:]
                return candidate(x,start,end)
            handle = modules[name].register_forward_hook(override,with_kwargs=True)
            try:
                score = float(evaluate())
                if not hit or not math.isfinite(score):
                    raise ValueError("missing segment evaluation or nonfinite cost")
                costs[key][index(r)] = score
            finally:
                handle.remove()
    return costs
