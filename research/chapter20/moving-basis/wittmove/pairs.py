"""Exact moment transport inside fixed pairs of latent coordinates."""
from operator import index
import math
from time import perf_counter

import torch
from wittalgebra.observe import IOProjection
from .transport import _checked_optimizer, _validate, _commit


def _change(w,t):
    # Rows are independent vectors split into consecutive pairs.
    return (w.reshape(len(w),-1,2).transpose(0,1)@t).transpose(0,1).reshape_as(w)


def _covariance(v,c,t):
    """Return the diagonal and cross entries of T.T C T per row and pair."""
    a,b = v[:,::2],v[:,1::2]
    x,y = t[:,0,0],t[:,1,0]
    z,w = t[:,0,1],t[:,1,1]
    first = (x*x)*a+(y*y)*b+(2*x*y)*c
    last = (z*z)*a+(w*w)*b+(2*z*w)*c
    cross = x*z*a+y*w*b+(x*w+y*z)*c
    return torch.stack((first,last),-1).flatten(1).clamp_min_(0),cross


def _propose(a,b,c,d,angle,scale,cutoff):
    # a,b are the column sums of U and D.T gradient squares.
    # c,d are matching cross terms, one per pair.
    floor = (a+b).mean()*.01+1e-30
    s = ((a+floor)/(b+floor)).pow(.25).clamp(1/scale,scale)
    both = (a/s.square()+b*s.square()).reshape(-1,2)
    product = s[::2]*s[1::2]
    off = c/product+d*product
    separation = both[:,0]-both[:,1]
    theta = (.5*torch.atan2(2*off,separation)+math.pi/4)%(math.pi/2)-math.pi/4
    corr = (2*off.abs())/(both.sum(1)+floor)
    theta = torch.where(corr>=cutoff,theta.clamp(-angle,angle),0.)
    cos,sin = theta.cos(),theta.sin()
    q = torch.stack((cos,-sin,sin,cos),-1).reshape(-1,2,2)
    return q,s.reshape(-1,2,1),theta,corr


class PairwiseBasis:
    """Rotate fixed adjacent pairs using exponentially weighted gradient moments.

    Start with a fresh AdamW, even ranks, CPU FP32/FP64. Observe after
    unscaling and clipping and immediately before every optimizer step.
    Call update immediately afterwards. Do not skip steps or change betas.
    Consumed gradients are cleared for changed factors. The optimizer owns
    first moments and variances, the controller owns the cross moments.
    """
    def __init__(self,model,optimizer,*,interval=25,angle=.08,scale=1.,cutoff=.08):
        self.interval = index(interval)
        if (self.interval<1 or not 0<=angle<=math.pi/4 or not 1<=scale<=2 or
                not 0<=cutoff<=1 or (angle==0 and scale==1)):
            raise ValueError("invalid update interval, angle, scaling limit or cutoff")
        self.angle,self.scale,self.cutoff = angle,scale,cutoff
        self.optimizer = optimizer
        groups = _checked_optimizer(optimizer)
        self.layers = {k:m for k,m in model.named_modules() if
                       isinstance(m,IOProjection) and m.down is not None}
        if not self.layers:
            raise ValueError("no factor pairs")
        self.beta = {}
        for m in self.layers.values():
            _validate(m,groups)
            if len(m.down)%2:
                raise ValueError("pairwise transport requires even ranks")
            for p in (m.up,m.down):
                if optimizer.state.get(p):
                    raise ValueError("start tracking with a fresh AdamW")
                self.beta[id(p)] = groups[id(p)]["betas"][1]
        if (len(self.beta)!=2*len(self.layers) or
                sum(id(p) in self.beta for _,p in model.named_parameters(remove_duplicate=False))!=len(self.beta)):
            raise ValueError("requires independent factor parameters")
        self.cross = {}
        self.n = 0
        self.pending = False

    def state_dict(self):
        """Save between completed steps along with model and optimizer states."""
        if self.pending:
            raise RuntimeError("finish the optimizer step and update first")
        def row(m):
            return tuple(self.cross[id(p)].clone() for p in (m.up,m.down))
        return dict(n=self.n,settings=(self.interval,self.angle,self.scale,self.cutoff),
                    cross={k:row(m) for k,m in self.layers.items()} if self.angle and self.n else {})

    def load_state_dict(self,record):
        """Construct with fresh AdamW, restore AdamW, then restore this history."""
        if self.pending or self.n:
            raise RuntimeError("restore into a new controller")
        n = index(record["n"])
        if n<0 or tuple(record["settings"])!=(self.interval,self.angle,self.scale,self.cutoff):
            raise ValueError("incompatible settings")
        data = record["cross"]
        if set(data)!=(set(self.layers) if n and self.angle else set()):
            raise ValueError("incompatible layers")
        restored = {}
        for k,m in self.layers.items():
            for i,p in enumerate((m.up,m.down)):
                step = self.optimizer.state.get(p,{}).get("step",0)
                if step!=n:
                    raise ValueError("load the matching optimizer before the controller")
                if data:
                    arr = data[k][i]
                    expected = (m.up.shape[0] if not i else m.down.shape[1],len(m.down)//2)
                    if (arr.shape!=expected or arr.dtype!=p.dtype or arr.device!=p.device
                            or not arr.isfinite().all()):
                        raise ValueError("invalid cross moments")
                    restored[id(p)] = arr.detach().clone()
        self.n,self.cross = n,restored

    @property
    def nbytes(self):
        return sum(t.numel()*t.element_size() for t in self.cross.values())

    @torch.no_grad()
    def observe(self):
        if self.pending:
            raise RuntimeError("missing update after observe")
        for m in self.layers.values():
            if m.up.grad is None or m.down.grad is None:
                raise RuntimeError("all factors need gradients")
        if self.angle:
            for m in self.layers.values():
                for p in (m.up,m.down):
                    g = p.grad if p is m.up else p.grad.T
                    if id(p) not in self.cross:
                        self.cross[id(p)] = torch.zeros_like(g[:,::2],memory_format=torch.contiguous_format)
                    beta = self.beta[id(p)]
                    self.cross[id(p)].mul_(beta).addcmul_(g[:,::2],g[:,1::2],value=1-beta)
        self.pending = True

    @torch.no_grad()
    def update(self):
        if not self.pending:
            raise RuntimeError("missing observe before update")
        self.pending = False
        self.n += 1
        if self.n%self.interval:
            return None
        start = perf_counter()
        actions,next_cross,changed,gain = [],{},[],{}
        rotated,total = 0,0
        for name,m in self.layers.items():
            u,d = m.up,m.down
            su,sd = self.optimizer.state[u],self.optimizer.state[d]
            a = su["exp_avg_sq"].sum(0)
            b = sd["exp_avg_sq"].sum(1)
            c = self.cross[id(u)].sum(0) if self.angle else torch.zeros_like(a[::2])
            f = self.cross[id(d)].sum(0) if self.angle else torch.zeros_like(b[::2])
            q,s,theta,corr = _propose(a,b,c,f,self.angle,self.scale,self.cutoff)
            gain[name] = float(corr.mean())
            total += len(theta)
            rotated += int(theta.count_nonzero())
            if not theta.any() and (s==1).all():
                continue
            changed.append(name)
            # New weights U S Q, D.T S^-1 Q. The two gradient maps swap.
            for p,state,x,w,t in ((u,su,u,q*s,q/s),(d,sd,d.T,q/s,q*s)):
                mu,v = state["exp_avg"],state["exp_avg_sq"]
                if p is d:
                    mu,v = mu.T,v.T
                new_w,new_mu = _change(x,w),_change(mu,t)
                if self.angle:
                    new_v,next_cross[id(p)] = _covariance(v,self.cross[id(p)],t)
                else:
                    new_v = _change(v,t.square())
                if any(not z.isfinite().all() for z in (new_w,new_mu,new_v)):
                    raise ValueError("nonfinite coordinate change")
                if p is d:
                    new_w,new_mu,new_v = new_w.T,new_mu.T,new_v.T
                actions.append((p,new_w,dict(state,exp_avg=new_mu.contiguous(),
                                              exp_avg_sq=new_v.contiguous())))
        _commit(self.optimizer,actions)
        self.cross.update(next_cross)
        return dict(step=self.n,changed=changed,gain=gain,elapsed_s=perf_counter()-start,
                    history_bytes=self.nbytes,rotated=rotated,pairs=total)
