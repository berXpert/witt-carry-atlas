"""Select reciprocal factor scales from AdamW second moments."""
from copy import deepcopy
from dataclasses import dataclass
from operator import index

import torch
from torch import nn
from wittalgebra.observe import IOProjection


class _Call(nn.Module):
    def __init__(self,model,forward):
        super().__init__()
        self.net = model
        self.callback = forward

    def forward(self,*args,**kwargs):
        return self.callback(self.net,*args,**kwargs)


@dataclass(frozen=True)
class MomentFrame:
    """A per-coordinate execution representation. Parameters stay canonical."""
    scales: dict
    before: float
    after: float

    def _mapping(self,model):
        result = {}
        for name,s in self.scales.items():
            m = model.get_submodule(name)
            if (type(m) is not IOProjection or m.down is None or
                    s.shape!=(len(m.down),) or s.dtype!=m.up.dtype or
                    s.device!=m.up.device):
                raise ValueError("frame and factor layout disagree")
            prefix = name+"." if name else ""
            result[prefix+"down"] = m.down/s[:,None]
            result[prefix+"up"] = m.up*s
        return result

    def call(self,model,*args,forward=None,**kwargs):
        """Autograd transports gradients before clipping. Use one caller at a time."""
        params = self._mapping(model)
        if forward is not None:
            model = _Call(model,forward)
            params = {"net."+k:v for k,v in params.items()}
        return torch.func.functional_call(model,params,args,kwargs)

    @torch.no_grad()
    def export(self,model):
        """Independent model for deployment. Ordinary AdamW on it changes learning."""
        result = deepcopy(model)
        for key,value in self._mapping(model).items():
            result.get_parameter(key).copy_(value)
        return result


@torch.no_grad()
def discover_frame(model,optimizer,*,max_exponent=6):
    """Minimize the summed second moment of gradients in execution units.

    For up'=up*s and down'=down/s the objective per latent coordinate
    is sum(v_up)/s^2 + sum(v_down)*s^2. Ties prefer the identity.
    Candidates are powers of two. A zero history has no reason to move.
    """
    from .stream import StreamAdamW
    bound = index(max_exponent)
    if not 0<=bound<=16:
        raise ValueError("expected an exponent bound between 0 and 16")
    if not isinstance(optimizer,(torch.optim.AdamW,StreamAdamW)):
        raise TypeError("AdamW moments required")
    if any(g.get("storage","fp32")!="fp32" for g in optimizer.param_groups):
        raise ValueError("requires canonical FP32 optimizer state")
    counts = {}
    for _,p in model.named_parameters(remove_duplicate=False):
        counts[id(p)] = counts.get(id(p),0)+1
    before = after = 0.
    values = {}
    exponents = [0]+[j for k in range(1,bound+1) for j in (-k,k)]
    candidates = torch.tensor([2.**k for k in exponents],dtype=torch.float64)
    sq = candidates.square()[:,None]
    for name,m in model.named_modules():
        if type(m) is not IOProjection or m.down is None:
            continue
        if any(counts[id(p)]!=1 for p in (m.up,m.down)):
            raise ValueError("shared factors require joint treatment")
        if m.up.device.type!="cpu" or m.up.dtype not in (torch.float32,torch.float64):
            raise ValueError("expected CPU FP32 or FP64")
        state = [optimizer.state.get(p,{}) for p in (m.up,m.down)]
        if any("exp_avg_sq" not in d for d in state) or state[0]["step"]!=state[1]["step"]:
            raise ValueError("need matched nonempty optimizer histories")
        a,b = [d["exp_avg_sq"].sum(axis,dtype=torch.float64)
               for d,axis in zip(state,(0,1))]
        objective = a/sq+b*sq
        if not objective.isfinite().all() or (objective<0).any():
            raise ValueError("invalid moment history")
        best,idx = objective.min(0)
        s = candidates[idx].to(m.up)
        if (not torch.equal(m.up*s/s,m.up) or
                not torch.equal(m.down/s[:,None]*s[:,None],m.down)):
            raise ValueError("scale change cannot be reversed in this dtype")
        values[name] = s
        before += float(objective[0].sum())
        after += float(best.sum())
    if not values:
        raise ValueError("expected trainable factor pairs")
    return MomentFrame(values,before,after)
