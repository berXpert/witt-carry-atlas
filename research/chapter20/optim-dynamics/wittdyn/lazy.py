"""Replay zero-gradient AdamW steps before an embedding row is read again."""
from math import isfinite

import torch
from torch import nn


class LazyEmbeddings:
    """CPU AdamW for untied dense embedding tables queried by the same IDs.

    Start with fresh moments. Pass the union of every input ID to prepare
    before forward. Compute and clip all gradients as usual. Call step once
    per optimizer update. Flush before any other reads, including evaluation,
    checkpointing and changing optimizers. Use model.zero_grad, since the
    ordinary optimizer should cover only other_parameters.
    """
    def __init__(self,model,*,betas=(.9,.999),weight_decay=.01,eps=1e-8):
        self.tables = {n:m.weight for n,m in model.named_modules()
                       if type(m) is nn.Embedding and m.weight.requires_grad}
        if not self.tables:
            raise ValueError("expected trainable embeddings")
        for m in model.modules():
            if type(m) is nn.Embedding and (m.max_norm is not None or m.sparse):
                raise ValueError("max_norm and sparse gradients are unsupported")
        params = list(self.tables.values())
        first = params[0]
        if first.device.type!="cpu" or first.dtype not in (torch.float32,torch.float64):
            raise ValueError("expected CPU float32 or float64")
        self.size = first.size(0)
        self.widths = [p.size(1) for p in params]
        ids = {id(p) for p in params}
        for p in params:
            if (p.size(0)!=self.size or p.device!=first.device or p.dtype!=first.dtype
                    or not p.is_contiguous() or p.size(1)%16):
                raise ValueError("expected contiguous, aligned tables with a shared vocabulary")
        if sum(id(p) in ids for _,p in model.named_parameters(remove_duplicate=False))!=len(ids):
            raise ValueError("embedding parameters must be untied")
        if not (len(betas)==2 and all(0<=b<1 for b in betas)
                and 0<eps and 0<=weight_decay and isfinite(eps+weight_decay)):
            raise ValueError("invalid hyperparameters")
        self.other_parameters = tuple(p for p in model.parameters() if id(p) not in ids)
        self.betas,self.weight_decay,self.eps = tuple(betas),weight_decay,eps
        self.m = first.new_zeros((self.size,sum(self.widths)))
        self.v = torch.zeros_like(self.m)
        self.history = []
        self.last = torch.full((self.size,),-1,dtype=torch.long)
        self.active = None
        self.work = dict(active=0,replayed=0,decay_only=0)

    def _gather(self,idx):
        return torch.cat([p.index_select(0,idx) for p in self.tables.values()],dim=1)

    def _scatter(self,idx,w):
        for p,part in zip(self.tables.values(),w.split(self.widths,dim=1)):
            p.index_copy_(0,idx,part)

    def _apply(self,w,m,v,g,j,*,dormant=False):
        b1,b2 = self.betas
        lr = self.history[j]
        if self.weight_decay:
            w.mul_(1-lr*self.weight_decay)
        m.lerp_(g,1-b1)
        v.mul_(b2)
        if not dormant:
            v.addcmul_(g,g,value=1-b2)
        denom = (v.sqrt()/(1-b2**(j+1))**.5).add_(self.eps)
        w.addcdiv_(m,denom,value=-lr/(1-b1**(j+1)))

    def _sync(self,idx):
        now = len(self.history)
        if not now or not len(idx):
            return
        lag = self.last[idx]
        virgin = idx[lag<0]
        if len(virgin) and self.weight_decay:
            # Zero momentum before first use. Round each decay separately.
            w = self._gather(virgin)
            for lr in self.history:
                w.mul_(1-lr*self.weight_decay)
            self._scatter(virgin,w)
            self.work["decay_only"] += len(virgin)*now
        sel = (lag>=0)&(lag<now)
        if sel.any():
            # Process chronologically. At step j the sorted prefix with
            # last<=j has a pending zero-gradient update. Group all tables.
            starts,order = lag[sel].sort()
            rows = idx[sel][order]
            w = self._gather(rows)
            m,v = self.m[rows],self.v[rows]
            zero = w.new_zeros(()).expand_as(w)
            begin = int(starts[0])
            lengths = torch.searchsorted(starts,torch.arange(begin,now),right=True).tolist()
            for j,n in enumerate(lengths,begin):
                self._apply(w[:n],m[:n],v[:n],zero[:n],j,dormant=True)
            self.work["replayed"] += sum(lengths)
            self._scatter(rows,w)
            self.m[rows],self.v[rows] = m,v
        self.last[idx] = now

    @torch.no_grad()
    def prepare(self,ids):
        """Synchronize all rows to be queried in this update."""
        if self.active is not None or ids.dtype not in (torch.int32,torch.int64):
            raise ValueError("prepare once per update with integer IDs")
        idx = torch.unique(ids.long())
        if (idx.device.type!="cpu" or not len(idx) or int(idx[0])<0
                or int(idx[-1])>=self.size):
            raise ValueError("invalid IDs")
        self._sync(idx)
        self.active = idx

    @torch.no_grad()
    def step(self,lr,*,verify=True):
        """Apply one global step. Disable checks only for known row-local gradients."""
        if self.active is None or not isfinite(lr) or lr<0 or not isfinite(lr*self.weight_decay):
            raise ValueError("prepare inputs and supply a valid rate")
        idx = self.active
        parts = []
        for p in self.tables.values():
            if p.grad is None or p.grad.layout!=torch.strided:
                raise ValueError("expected a dense gradient on every table")
            g = p.grad.index_select(0,idx)
            if verify and (torch.count_nonzero(g)!=torch.count_nonzero(p.grad)
                           or not torch.isfinite(g).all()):
                raise ValueError("gradient outside prepared rows or nonfinite")
            parts.append(g)
        self.history.append(float(lr))
        w,m,v = self._gather(idx),self.m[idx],self.v[idx]
        self._apply(w,m,v,torch.cat(parts,1),len(self.history)-1)
        self.m[idx],self.v[idx] = m,v
        self._scatter(idx,w)
        self.work["active"] += len(idx)
        self.last[idx] = len(self.history)
        self.active = None

    @torch.no_grad()
    def flush(self):
        """Materialize all weights. Return AdamW moments by table name as views."""
        if self.active is not None:
            raise ValueError("finish the pending step before flushing")
        self._sync(torch.arange(self.size))
        return dict(zip(self.tables,zip(self.m.split(self.widths,1),self.v.split(self.widths,1))))

    def as_adamw(self,lr):
        """Flush and fork independent ordinary AdamW state for the tables only.

        Keep the separate optimizer for other_parameters. Switch over at a
        step boundary and retire this controller before updating weights.
        """
        states = self.flush()
        result = torch.optim.AdamW(self.tables.values(),lr=lr,betas=self.betas,
                                   eps=self.eps,weight_decay=self.weight_decay)
        if self.history:
            for name,p in self.tables.items():
                m,v = states[name]
                result.state[p] = dict(step=torch.tensor(float(len(self.history))),
                                       exp_avg=m.clone(memory_format=torch.contiguous_format),
                                       exp_avg_sq=v.clone(memory_format=torch.contiguous_format))
        return result
