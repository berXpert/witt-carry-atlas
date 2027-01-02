"""Train singular factors of multiple frozen affine modules in their original graph."""
from collections import Counter
import torch
from torch import nn
from wittmove import ResidualProjection


class ProjectionStack:
    """Replace selected affine modules of a frozen model, in place.

    Supply a mapping of dotted paths to ranks. By default all selected biases
    that exist train. Pass a subset of paths as train_bias to freeze the remaining biases.
    List GPT-2 Conv1D or other input-by-output affine paths in transposed.
    Other paths require ordinary nn.Linear layers. Explicitly opt in to
    matching affine nn.Linear subclasses via linear_like. All trainable weights
    must start as independent CPU float32 or float64 tensors.

    Construct before the optimizer. The original modules remain available
    for merge_ and are held separately during training. Merge only after
    finishing training and discarding the optimizer.
    """
    def __init__(self,model,ranks,*,transposed=(),linear_like=(),train_bias=None):
        if not isinstance(model,nn.Module) or not ranks:
            raise ValueError("provide a frozen model and at least one rank")
        self.model = model
        self.transposed = set(transposed)
        linear_like = set(linear_like)
        train_bias = None if train_bias is None else set(train_bias)
        if ((self.transposed & linear_like) or
                (self.transposed|linear_like|(train_bias or set()))-set(ranks)):
            raise ValueError("unknown projection or conflicting orientation")
        if any(p.requires_grad or p.grad is not None for p in model.parameters()):
            raise ValueError("freeze the base model and clear gradients first")
        counts = Counter(id(p) for _,p in model.named_parameters(remove_duplicate=False))
        self.original,self.layers = {},{}
        for name,k in ranks.items():
            if not name or any(name.startswith(path+".") for path in ranks):
                raise ValueError("projection paths must be disjoint submodules")
            m = model.get_submodule(name)
            has_bias = getattr(m,"bias",None) is not None
            expected = {"weight","bias"} if has_bias else {"weight"}
            if ((name in self.transposed and isinstance(m,nn.Linear)) or
                    (name in linear_like and not isinstance(m,nn.Linear)) or
                    (name not in self.transposed|linear_like and type(m) is not nn.Linear) or
                    set(dict(m.named_parameters()))!=expected or counts[id(m.weight)]!=1 or
                    (has_bias and counts[id(m.bias)]!=1) or m.weight.ndim!=2):
                raise ValueError("expected independent affine projections")
            if not has_bias and train_bias is not None and name in train_bias:
                raise ValueError("cannot train a missing bias")
            w = m.weight.T if name in self.transposed else m.weight
            bias = m.bias if has_bias else w.new_zeros(w.size(0))
            layer = ResidualProjection(w,bias,k).train(m.training)
            layer.active.bias.requires_grad_(has_bias and (train_bias is None or name in train_bias))
            self.original[name],self.layers[name] = m,layer
        self._replace(self.layers)

    def _replace(self,modules):
        for name,m in modules.items():
            base,_,key = name.rpartition(".")
            setattr(self.model.get_submodule(base),key,m)

    def _check(self):
        if not self.layers or any(self.model.get_submodule(k) is not m
                                  for k,m in self.layers.items()):
            raise RuntimeError("projections were already merged or replaced")

    def parameters(self):
        """Parameters to pass to the training optimizer."""
        self._check()
        return (p for layer in self.layers.values() for p in layer.parameters() if p.requires_grad)

    @torch.no_grad()
    def merge_(self):
        """Fold updated factors back into the frozen base modules, restoring their layouts."""
        self._check()
        edits = []
        for name,m in self.original.items():
            w,b = self.layers[name].merged()
            if name in self.transposed:
                w = w.T
            has_bias = getattr(m,"bias",None) is not None
            if (w.shape!=m.weight.shape or (has_bias and b.shape!=m.bias.shape) or
                    (not has_bias and b.count_nonzero()) or
                    not torch.isfinite(w).all() or not torch.isfinite(b).all()):
                raise ValueError("incompatible or nonfinite update")
            edits.append((m,w,b))
        for m,w,b in edits:
            m.weight.copy_(w)
            if getattr(m,'bias',None) is not None:
                m.bias.copy_(b)
        self._replace(self.original)
        self.layers.clear()
        self.original.clear()
        return self.model



@torch.no_grad()
def rescale_stack_(model,scale):
    """Reciprocally rescale all fitted factors before optimizer construction."""
    import math
    scale = float(scale)
    if not math.isfinite(scale) or scale<=0:
        raise ValueError("expected a finite positive scale")
    updates = {}
    for layer in model.modules():
        if isinstance(layer,ResidualProjection):
            u,d = layer.active.up,layer.active.down
            if u in updates or d in updates or u is d or u.grad is not None or d.grad is not None:
                raise ValueError("expected independent factors without gradients")
            updates[u],updates[d] = u*scale,d/scale
    if not updates or any(not w.isfinite().all() or ((p!=0)&(w==0)).any()
                          for p,w in updates.items()):
        raise ValueError("absent factor stack or unsafe scale")
    for p,w in updates.items():
        p.copy_(w)
    return model


def discover_stack_scale(reference,candidate,support,train_step,readout,*,
                         scales=(.25,.5,1.,2.,4.),checkpoints=(1,4,8)):
    """Pick a pre-optimizer basis via training-only prediction trajectories.

    Both models must be deterministic, deepcopy-safe and in evaluation mode.
    train_step(model) makes a fresh closure which accepts a support batch and
    takes one optimizer step. readout(model) returns logits on separate fixed
    training examples. Use the same update schedule on every branch. The
    inputs and real training optimizer are untouched. Returns a scale and
    a list of per-checkpoint mean KLs per scale. Apply the chosen scale with
    rescale_stack_ before constructing the real optimizer.
    """
    import math
    from copy import deepcopy
    from operator import index
    from torch.nn.functional import log_softmax,kl_div
    support = tuple(support)
    checks = tuple(map(index,checkpoints))
    choices = tuple(map(float,scales))
    if (not checks or checks!=tuple(sorted(set(checks))) or checks[0]<1
            or checks[-1]>len(support) or not choices or len(set(choices))!=len(choices)
            or any(not math.isfinite(v) or v<=0 for v in choices)):
        raise ValueError("invalid checkpoints, support or candidate scales")
    if any(m.training for model in (candidate,reference) for m in model.modules()):
        raise ValueError("expected deterministic evaluation mode")

    def trace(model,scale=None):
        trial = deepcopy(model)
        if scale is not None:
            rescale_stack_(trial,scale)
        step = train_step(trial)
        out = []
        for i,batch in enumerate(support[:checks[-1]],1):
            with torch.enable_grad():
                step(batch)
            if i in checks:
                with torch.no_grad():
                    raw = readout(trial)
                    if raw.ndim<2 or raw.size(-1)<2 or not raw.numel() or not raw.isfinite().all():
                        raise ValueError("expected finite probe logits")
                    out.append(log_softmax(raw.reshape(-1,raw.size(-1)).double(),-1))
        return out

    target = trace(reference)
    rows = []
    for s in choices:
        path = trace(candidate,s)
        if any(y.shape!=z.shape for y,z in zip(path,target)):
            raise ValueError("incompatible output spaces")
        errors = [float(kl_div(y,z,log_target=True,reduction="batchmean")) for y,z in zip(path,target)]
        if not all(math.isfinite(v) for v in errors):
            raise ValueError("nonfinite trajectory divergence")
        rows.append(dict(scale=s,kl=errors))
    return min(rows,key=lambda r:sum(r["kl"]))["scale"],rows
