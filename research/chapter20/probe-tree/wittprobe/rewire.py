"""Train directly in compact coordinates with discrete leaf exchanges."""
from contextlib import contextmanager
from dataclasses import dataclass
import math

import torch
from witthier import OrderedProjection


@dataclass(frozen=True)
class Swap:
    name: str
    axis: str
    left: int
    right: int
    gain: float


def _gains(z,grad,width):
    # Let S = grad.T @ z. For a swap of coordinates i and j, the negative
    # directional derivative is Sii + Sjj - Sij - Sji. Stacked output parts
    # fold into the sample axis because their external order is shared.
    x = z.detach().reshape(-1,width)
    g = grad.detach().reshape(-1,width)
    cross = g.T @ x
    d = cross.diagonal()
    return d[:,None]+d[None,:]-cross-cross.T


def _best(score,groups):
    n = len(score)
    ids = torch.arange(n,device=score.device)//(n//groups)
    index = int(score.masked_fill(ids[:,None]>=ids[None,:],-torch.inf).argmax())
    return divmod(index,n)


def compact_lm(config,layouts,*,start="identity",seed=35):
    """Initialize a HierarchyLM directly from a compact TreeLM weight stream.

    Supply five rank dictionaries and a grouped config with rotation=1.
    Pass start="interleave" for fixed cross-leaf mixing or "shuffle" for
    independent random input and output orders. The global PyTorch RNG
    initializes coefficients. Here seed controls only the optional shuffle.
    """
    from witthier.model import HierarchyLM
    from witttree.model import TreeLM,projections

    if start not in ("identity","shuffle","interleave") or config.rotation!=1:
        raise ValueError("expected identity, shuffle or interleave and rotation=1")
    src = TreeLM(config,layouts)
    model = HierarchyLM(src.config,{f"{i}.{name}":layouts[i] for i,name,_ in projections(src)})
    for key in ("source_pos","target_pos","tokens","readout","norms"):
        setattr(model,key,getattr(src,key))
    rng = torch.Generator().manual_seed(seed)
    for i,name,p in projections(src):
        layer = getattr(model.layers[i],name)
        layer.bias = p.bias
        p.bias = None
        layer.tree = p
        if start=="shuffle":
            layer.take.copy_(torch.randperm(layer.i,generator=rng))
            layer.restore.copy_(torch.randperm(layer.o,generator=rng))
        if start=="interleave" and name in ("qkv","reduce"):
            # Each head receives alternating groups. FFN reductions read
            # alternating expansion groups with the same permutation rule.
            order = layer.take if name=="reduce" else layer.restore
            j = torch.arange(len(order),device=order.device)
            order.copy_((j%p.g)*(len(order)//p.g)+j//p.g)
    return model


class Rewire:
    """Exchange internal channel slots, leaving all coefficients and Adam state intact.

    Wrap one or more training forward/backward pairs in observe(). After the
    optimizer step, call choose() with a scalar, deterministic training-loss
    closure for another training batch. No optimizer or parameter is replaced.
    Use the closure with gradients disabled and without stateful training layers.
    """
    def __init__(self,model):
        self.maps = {name:p for name,p in model.named_modules() if isinstance(p,OrderedProjection)}
        if not self.maps:
            raise ValueError("expected at least one OrderedProjection")
        self._scores = {}
        self._active = False

    @contextmanager
    def observe(self):
        if self._active:
            raise RuntimeError("capture already active")
        def hook(name,axis,z,width):
            if not z.requires_grad:
                return
            snapshot = z.detach()
            def add(grad):
                if self._active:
                    key = (name,axis)
                    self._scores[key] = self._scores.get(key,0)+_gains(snapshot,grad,width)
            z.register_hook(add)
        def record(name,p):
            def collect(layer,args,out):
                hook(name,"in",args[0],p.i)
                hook(name,"out",out,p.o)
            return collect
        handles = []
        self._active = True
        try:
            for name,p in self.maps.items():
                handles.append(p.tree.register_forward_hook(record(name,p)))
            yield
        except BaseException:
            self._scores.clear()
            raise
        finally:
            self._active = False
            for handle in handles:
                handle.remove()

    @torch.no_grad()
    def propose(self,*,random_generator=None):
        """One candidate per observed projection. Optional CPU generator for a random control."""
        if self._active or not self._scores:
            raise RuntimeError("finish at least one observed training backward first")
        best = {}
        for (name,axis),scores in self._scores.items():
            if not torch.isfinite(scores).all():
                raise ValueError("nonfinite training signal")
            p = self.maps[name]
            if random_generator is None:
                i,j = _best(scores,p.g)
                gain = float(scores[i,j])
            else:
                n = len(scores)
                size = n//p.g
                a,b = torch.randperm(p.g,generator=random_generator)[:2].tolist()
                i,j = (torch.randint(size,(2,),generator=random_generator)+
                       torch.tensor([a,b])*size).tolist()
                gain = float(torch.rand((),generator=random_generator))
            if gain>0 and (name not in best or best[name].gain<gain):
                best[name] = Swap(name,axis,i,j,gain)
        self._scores.clear()
        return sorted(best.values(),key=lambda s:-s.gain)

    @torch.no_grad()
    def apply(self,swaps):
        """Apply valid slot exchanges in order. Reversing the list undoes the change."""
        if self._active:
            raise RuntimeError("cannot update during capture")
        swaps = list(swaps)
        for s in swaps:
            p = self.maps[s.name]
            if s.axis not in ("in","out"):
                raise ValueError("unknown axis")
            n = p.i if s.axis=="in" else p.o
            if not (0<=s.left<n and 0<=s.right<n) or s.left//(n//p.g)==s.right//(n//p.g):
                raise ValueError("expected two indices from distinct leaves")
        for s in swaps:
            p = self.maps[s.name]
            i,j = s.left,s.right
            if s.axis=="in":
                p.take[[i,j]] = p.take[[j,i]]
            else:
                # restore maps native outputs to internal slots.
                z = p.restore
                p.restore.copy_(torch.where(z==i,j,torch.where(z==j,i,z)))

    @torch.no_grad()
    def choose(self,loss,*,counts=(1,3,6),random_generator=None):
        """Compare unmodified and candidate layouts on the same fresh training batch."""
        if not counts or any(not isinstance(k,int) or k<1 for k in counts):
            raise ValueError("expected positive proposal sizes")
        proposals = self.propose(random_generator=random_generator)
        before = best = float(loss())
        if not math.isfinite(before):
            raise ValueError("nonfinite initial loss")
        chosen = []
        tested = 0
        for k in sorted({min(len(proposals),n) for n in counts}):
            if not k:
                continue
            candidates = proposals[:k]
            self.apply(candidates)
            try:
                value = float(loss())
            finally:
                self.apply(reversed(candidates))
            tested += 1
            if math.isfinite(value) and value<best:
                chosen,best = candidates,value
        self.apply(chosen)
        return chosen,dict(before=before,after=best,forwards=1+tested)
