"""Adapt a dense projection through a trainable subspace, with a frozen residual."""
from operator import index

import torch
from torch import nn
from torch.nn import functional as F
from wittalgebra.observe import IOProjection


class ResidualProjection(nn.Module):
    """Real CPU output projection W = residual + U D, trainable bias.

    Initialize with the leading singular components of a dense matrix.
    The fixed residual retains the remainder of the original map. This
    preserves deployed storage and reduces trainable parameters.
    """
    def __init__(self,weight,bias,rank):
        super().__init__()
        k = index(rank)
        if (weight.ndim!=2 or not 1<=k<=min(weight.shape) or bias.shape!=(weight.shape[0],)
                or weight.device.type!="cpu" or weight.dtype not in (torch.float32,torch.float64)
                or bias.device!=weight.device or bias.dtype!=weight.dtype
                or not torch.isfinite(weight).all() or not torch.isfinite(bias).all()):
            raise ValueError("expected a finite [output,input] matrix, bias and valid rank")
        with torch.no_grad():
            u,s,v = torch.linalg.svd(weight.double(),full_matrices=False)
            up = (u[:,:k]*s[:k].sqrt()).to(weight)
            down = (v[:k]*s[:k,None].sqrt()).to(weight)
            self.active = IOProjection(down,up,bias)
            self.register_buffer("residual",weight-up@down)

    def forward(self,x):
        return F.linear(x,self.residual)+self.active(x)

    @torch.no_grad()
    def merged(self):
        """Return standalone dense [output,input] weights and a bias copy.

        Transpose the weight before assigning it to a GPT-2 Conv1D module.
        """
        return self.residual+self.active.up@self.active.down,self.active.bias.clone()


def guarded_update(controller,layer,loss,support,score):
    """Accept a transport only if disposable AdamW steps reduce probe loss.

    For a single deterministic eval-mode IOProjection and a dedicated
    optimizer. Call after observe() and optimizer.step() in place of
    controller.update(). Support and score are separate training-only
    batches. The consumed gradients are never reused. Assumes optimizer
    hooks and model forwards are free of external side effects.
    """
    from copy import deepcopy
    from time import perf_counter
    from .transport import EvolvingBasis
    if not isinstance(controller,EvolvingBasis):
        raise TypeError("the loss guard needs a windowed EvolvingBasis")
    if (not isinstance(layer,IOProjection) or layer.training or
            list(controller.layers.values())!=[layer]):
        raise ValueError("expected one deterministic factor pair")
    opt = controller.optimizer
    params = [p for g in opt.param_groups for p in g["params"]]
    if set(map(id,params))!=set(map(id,layer.parameters())):
        raise ValueError("use a dedicated optimizer")
    if (controller.n+1)%controller.interval:
        return controller.update()

    def evaluate():
        trial,optimizer = deepcopy((layer,opt))
        with torch.enable_grad():
            for batch in support:
                optimizer.zero_grad(set_to_none=True)
                loss(trial,batch).backward()
                nn.utils.clip_grad_norm_(trial.parameters(),1.,error_if_nonfinite=True)
                optimizer.step()
        with torch.no_grad():
            result = loss(trial,score)
            if result.ndim or not torch.isfinite(result):
                raise ValueError("expected finite scalar trial loss")
            return float(result)

    support = tuple(support)
    if not support:
        raise ValueError("supply at least one trial batch")
    start = perf_counter()
    original = evaluate()
    # The transport commits a new pair and its optimizer buffers in place.
    saved = [(p,p.detach().clone(),deepcopy(opt.state.get(p))) for p in params]
    accepted = False
    try:
        event = controller.update()
        candidate = evaluate() if event["changed"] else original
        accepted = candidate<original
    finally:
        if not accepted:
            with torch.no_grad():
                for p,value,state in saved:
                    p.copy_(value)
                    p.grad = None
                    if state is None:
                        opt.state.pop(p,None)
                    else:
                        opt.state[p] = state
    event.update(proposed=event["changed"],before_loss=original,trial_loss=candidate,
                 accepted=accepted,total_s=perf_counter()-start)
    if not accepted:
        event["changed"] = []
    return event
