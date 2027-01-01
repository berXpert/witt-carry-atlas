"""Move a fixed rank budget between projections during training."""
from dataclasses import replace

import torch

from .model import TreeLM,projections
from .projection import Edge,levels


def _gain(grad,h):
    # grad is the full weight gradient in (part, out, in) order.
    # A unit of rank buys one independent singular direction in every
    # sibling rectangle. Sum their squared gains and the two maps' gains.
    p,o,i = grad.shape
    x = grad.reshape(p,h,o//h,h,i//h)
    ids = torch.arange(h,device=x.device)
    other = ids^1 if h>1 else ids
    rects = x[:,ids,:,other,:].reshape(h,p*(o//h),i//h)
    return torch.linalg.svdvals(rects).square().sum(0)


def _migrate(tensor,dim,ids,size):
    shape = list(tensor.shape)
    shape[dim] = size
    out = tensor.new_zeros(shape)
    out.narrow(dim,0,len(ids)).copy_(tensor.index_select(dim,ids))
    return out


@torch.no_grad()
def _resize(p,h,count,optim):
    key = str(h)
    prev = p.edges[key] if key in p.edges else None
    old = prev.down.size(1) if prev is not None else 0
    if old == count:
        return
    if count:
        edge = Edge(p.i,p.o,p.parts,h,count).to(p.blocks)
    if old and count:
        # Preserve the largest rank-one terms. The two ends live on
        # opposite children for h > 1. Keep the same ordering in Adam.
        up = prev.up.square().sum((1,2))
        if h>1:
            up = up.view(h//2,2,old).flip(1).reshape(h,old)
        strength = (up*prev.down.square().sum(2)).sum(0)
        ids = (torch.argsort(strength,descending=True)[:count].sort().values
               if count < old else torch.arange(old,device=p.blocks.device))
        for dim,a,b in ((1,prev.down,edge.down),(3,prev.up,edge.up)):
            b.narrow(dim,0,len(ids)).copy_(a.index_select(dim,ids))
            if a in optim.state:
                optim.state[b] = {k:(_migrate(v,dim,ids,count)
                                  if torch.is_tensor(v) and v.shape==a.shape else v)
                                  for k,v in optim.state[a].items()}
    if old:
        for parameter in prev.parameters():
            optim.state.pop(parameter,None)
        del p.edges[key]
    if count:
        p.edges[key] = edge
        # Stable accumulation order, including after save and reload.
        p.edges = torch.nn.ModuleDict(sorted(p.edges.items(),key=lambda kv:int(kv[0])))


class RankController:
    """Estimate marginal ranks from a training batch and reallocate after a step.

    Call capture() immediately before the forward pass on a calibration
    batch. Complete backward and optimizer.step(), then rebalance(). Only
    single-group AdamW is supported. Use the same optimizer throughout.
    """
    def __init__(self,model,*,levels_mode="online",moves=5,decay=.6):
        if not isinstance(model,TreeLM):
            raise TypeError("expected TreeLM")
        if levels_mode not in ("online","online_flat","online_mix"):
            raise ValueError("invalid levels mode")
        if not 0<=decay<1 or not isinstance(moves,int) or moves<1:
            raise ValueError("invalid score decay or move limit")
        self.model = model
        self.axes = []
        self.decay,self.moves = decay,moves
        for g in model.config.groups:
            keys = levels(g)
            if levels_mode=="online_mix":
                keys = (1,)+keys
            if levels_mode=="online_flat":
                keys = (1,)
            self.axes.append(keys)
        for choices,row in zip(self.axes,model.layout):
            if not set(row)<=set(choices):
                raise ValueError("initial ranks outside allowed levels")
        self.scores = {}
        self.grads = {}
        self.hooks = []

    def capture(self):
        if self.hooks:
            raise RuntimeError("pending capture")
        self.grads = {}
        def observe(p,args,y):
            x = args[0].detach().reshape(-1,p.i)
            start = args[1] if len(args)>1 else 0
            def collect(dy):
                if p not in self.grads:
                    self.grads[p] = x.new_zeros((p.parts,p.o,p.i))
                grad = dy.reshape(-1,dy.shape[-1]).T @ x
                z = grad.view(-1,p.o,p.i)
                self.grads[p][start:start+len(z)].add_(z)
            y.register_hook(collect)
        for _,_,p in projections(self.model):
            self.hooks.append(p.register_forward_hook(observe))

    def cancel(self):
        for hook in self.hooks:
            hook.remove()
        self.hooks = []
        self.grads = {}

    @torch.no_grad()
    def rebalance(self,optimizer,step):
        grads = self.grads
        self.cancel()
        if not isinstance(optimizer,torch.optim.AdamW) or len(optimizer.param_groups)!=1:
            raise ValueError("expected single-group AdamW")
        if set(optimizer.param_groups[0]["params"])!=set(self.model.parameters()):
            raise ValueError("optimizer must cover the entire model")
        if len(grads)!=10:
            raise RuntimeError("capture a training batch first")
        gains = {}
        for i,name,p in projections(self.model):
            for h in self.axes[i]:
                z = _gain(grads[p],h)
                if (i,h) in gains:
                    old = gains[i,h]
                    n = min(len(old),len(z))
                    z = old[:n]+z[:n]
                gains[i,h] = z
        # Compare shapes using the same mini-batch. Normalize for a changing
        # loss scale before smoothing across successive captures.
        if not all(torch.isfinite(v).all() for v in gains.values()):
            raise ValueError("nonfinite gradient scores")
        scale = max(float(s[0]) for s in gains.values())
        layout = self.model.layout
        counts = {(i,h):layout[i].get(h,0) for i,h in gains}
        for key,s in gains.items():
            v = s/max(scale,1e-30)
            if key in self.scores:
                v = self.scores[key]*self.decay+v*(1-self.decay)
            self.scores[key] = v
        if scale>0:
            for _ in range(self.moves):
                donors = [k for k,n in counts.items() if n]
                if not donors:
                    break
                src = min(donors,key=lambda k:float(self.scores[k][counts[k]-1]))
                # The adapter also stores a per-module rank in wittrank.Config.
                totals = [sum(counts[i,h] for h in allowed)
                          for i,allowed in enumerate(self.axes)]
                candidates = [k for k,n in counts.items() if n<len(self.scores[k])
                              and (k[0]==src[0] or totals[k[0]]<self.model.config.width)]
                if not candidates:
                    break
                dst = max(candidates,key=lambda k:float(self.scores[k][counts[k]]))
                if self.scores[src][counts[src]-1]>=self.scores[dst][counts[dst]]:
                    break
                counts[src] -= 1
                counts[dst] += 1
        for i,name,p in projections(self.model):
            for h in self.axes[i]:
                _resize(p,h,counts[i,h],optimizer)
        optimizer.param_groups[0]["params"] = list(self.model.parameters())
        updated = self.model.layout
        self.model.config = replace(self.model.config,rank=tuple(sum(r.values()) for r in updated))
        return dict(step=step,layout=updated)
