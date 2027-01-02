"""Shared reference update for the integer experiments."""
import torch
from torch.nn import functional as F
from examples import large as lm
from wittstep.suffix import suffix_logits


def logits(m,x,mode):
    if mode in ("full","bias","naive"):
        policy = {"full":True,"bias":"bias","naive":False}[mode]
        return suffix_logits(m,x,lm.SPAN,stable=policy)
    return m(x)[:,-lm.SPAN:]


def update(m,opt,b,j,mode):
    import math
    opt.param_groups[0]["lr"] = lm.LR*min((j+1)/30,1)*(.55+.45*math.cos(math.pi*j/lm.TOTAL))
    opt.zero_grad(set_to_none=True)
    z = logits(m,b[0],mode)
    loss = F.cross_entropy(z.flatten(0,1),b[1].flatten())
    loss.backward()
    torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True)
    opt.step()
    return float(loss.detach())
