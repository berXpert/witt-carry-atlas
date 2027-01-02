"""Coordinate changes between AdamW updates for real low-rank affine factors."""
import math
from operator import index
from time import perf_counter

import torch
from wittalgebra.observe import IOProjection
from wittlearn import metric_transform


def _checked_optimizer(optimizer):
    if not isinstance(optimizer,torch.optim.AdamW):
        raise ValueError("requires torch.optim.AdamW")
    groups = {}
    for g in optimizer.param_groups:
        if any(g.get(k) for k in ("amsgrad","differentiable","capturable","maximize")):
            raise ValueError("unsupported AdamW option")
        for p in g["params"]:
            groups[id(p)] = g
    return groups


def _validate(layer,groups):
    if not isinstance(layer,IOProjection) or layer.down is None or not len(layer.down):
        raise ValueError("expected nonempty IOProjection factors")
    u,d = layer.up,layer.down
    if (u.device.type!="cpu" or d.device.type!="cpu" or u.dtype!=d.dtype or
            u.dtype not in (torch.float32,torch.float64) or
            any(not p.requires_grad or id(p) not in groups for p in (u,d))):
        raise ValueError("expected trainable CPU factor pairs in this optimizer")


def _seconds(v,t,tail,history,beta):
    # Each row stores the diagonal of a raw second moment.
    if tail is None:
        return v@t.square()
    count = len(history)
    out = (tail@t.square())*(beta**count)
    if count:
        raw = torch.stack(history)@t
        weights = t.new_tensor([(1-beta)*beta**j for j in reversed(range(count))])
        out.add_((raw.square()*weights[:,None,None]).sum(0))
    return out


def _migrate(optimizer,groups,layer,r,mode,recent=None):
    u,d = layer.up,layer.down
    if (not isinstance(r,torch.Tensor) or r.shape!=(len(d),len(d)) or r.device.type!="cpu"
            or r.dtype not in (torch.float32,torch.float64) or not torch.isfinite(r).all()):
        raise ValueError("invalid coordinate matrix")
    r = r.double()
    inverse,info = torch.linalg.inv_ex(r)
    if info.item() or not torch.isfinite(inverse).all():
        raise ValueError("singular coordinate matrix")
    new_u,new_d = (u.double()@r).to(u),(inverse@d.double()).to(d)
    if not torch.isfinite(new_u).all() or not torch.isfinite(new_d).all():
        raise ValueError("nonfinite transformed weights")
    actions = []
    for p,w,t,transpose in ((u,new_u,inverse.T,False),(d,new_d,r,True)):
        prior = optimizer.state.get(p)
        state = None
        if prior and mode!="reset":
            def rows(z):
                return z.T if transpose else z
            t = t.to(p)
            mu = rows(prior["exp_avg"])@t
            v = rows(prior["exp_avg_sq"])
            tail,hist = (None,()) if recent is None else recent[id(p)]
            second = _seconds(v,t,tail,hist,groups[id(p)]["betas"][1])
            state = dict(prior,exp_avg=rows(mu).contiguous(),exp_avg_sq=rows(second).contiguous())
            if not torch.isfinite(mu).all() or not torch.isfinite(second).all() or (second<0).any():
                raise ValueError("unsafe optimizer state")
        actions.append((p,w,state))
    return actions


def _commit(optimizer,actions):
    for p,w,state in actions:
        p.copy_(w)
        p.grad = None
        if state is not None:
            optimizer.state[p] = state
        else:
            optimizer.state.pop(p,None)


@torch.no_grad()
def move_pair_(layer,r,optimizer,*,state="diagonal"):
    """Install U R and R^-1 D after a step. Discard consumed factor gradients.

    Diagonal second-moment transport is exact for diagonal changes and
    permutations. Arbitrary rotations lose cross terms. First moments
    use the exact gradient coordinate change. Reset discards both moments.
    """
    if state not in ("diagonal","reset"):
        raise ValueError("unsupported state policy")
    groups = _checked_optimizer(optimizer)
    _validate(layer,groups)
    _commit(optimizer,_migrate(optimizer,groups,layer,r,state))


def _gram(pair,start=0,step=1):
    def sum_gram(rows):
        z = torch.cat(rows[start::step]).double()
        return z.T@z
    return tuple(sum_gram(row) for row in pair)


def _orientation(a,b,ridge,limit,scale):
    unit = float((a.trace()+b.trace())/(2*len(a)))
    eye = torch.eye(len(a),dtype=a.dtype)
    if not unit:
        return eye
    a,b = a+eye*(ridge*unit),b+eye*(ridge*unit)
    if scale:
        return torch.diag((a.diagonal()/b.diagonal()).pow(.25).clamp(1/limit,limit))
    r = metric_transform(a,b,limit=limit)
    inv = torch.linalg.inv(r)
    total = inv@a@inv.T+r.T@b@r
    return r@torch.linalg.eigh((total+total.T)*.5).eigenvectors

def _gain(a,b,r):
    """Fractional reduction in the sum of per-axis gradient RMS proxies."""
    inv = torch.linalg.inv(r)
    prior = (a+b).diagonal().clamp_min(0).sqrt().sum()
    after = (inv@a@inv.T+r.T@b@r).diagonal().clamp_min(0).sqrt().sum()
    return float(1-after/prior) if prior>0 else 0.


class EvolvingBasis:
    """Observe clipped gradients before AdamW.step(), update just afterwards.

    'drift' adapts only layers whose proposal trained on alternating batches
    improves the proxy on the other batches. 'periodic' always rotates.
    'scale' only rescales. Window replay transports the last window exactly
    while approximating earlier second moments by their diagonal.
    """
    def __init__(self,model,optimizer,*,interval=100,window=8,policy="drift",
                 state="window",threshold=.04,ridge=.01,limit=1.35):
        self.interval,self.window = index(interval),index(window)
        if (not 4<=self.window<=self.interval or policy not in ("drift","periodic","scale")
                or state not in ("window","diagonal","reset") or not 0<=threshold<=1
                or not 0<ridge<=1 or not 1<=limit<=10):
            raise ValueError("invalid window, interval, policy or conditioning")
        self.policy,self.state = policy,state
        self.threshold,self.ridge,self.limit = threshold,ridge,limit
        self.optimizer = optimizer
        self.groups = _checked_optimizer(optimizer)
        self.layers = {name:m for name,m in model.named_modules() if
                       isinstance(m,IOProjection) and m.down is not None}
        if not self.layers:
            raise ValueError("no factor pairs")
        for m in self.layers.values():
            _validate(m,self.groups)
        selected = {id(p) for m in self.layers.values() for p in (m.up,m.down)}
        if (len(selected)!=2*len(self.layers) or
                sum(id(p) in selected for _,p in model.named_parameters(remove_duplicate=False))!=len(selected)):
            raise ValueError("requires independent factor parameters")
        self.n = 0
        self.history = {}
        self.pending = False

    @torch.no_grad()
    def observe(self):
        if self.pending:
            raise RuntimeError("missing update after observe")
        if self.n%self.interval >= self.interval-self.window:
            for m in self.layers.values():
                for p in (m.up,m.down):
                    if p.grad is None or id(p) not in self.groups:
                        raise RuntimeError("missing or changed factors, rebuild controller")
                    transpose = p is m.down
                    if id(p) not in self.history:
                        v = self.optimizer.state.get(p,{}).get("exp_avg_sq")
                        if v is None:
                            v = torch.zeros_like(p)
                        self.history[id(p)] = (v.T if transpose else v).clone(),[]
                    self.history[id(p)][1].append((p.grad.T if transpose else p.grad).clone())
        self.pending = True

    @torch.no_grad()
    def update(self):
        if not self.pending:
            raise RuntimeError("call observe before optimizer.step()")
        self.pending = False
        self.n += 1
        if self.n%self.interval:
            return None
        begin = perf_counter()
        history,self.history = self.history,{}
        actions,gains,changed = [],{},[]
        for name,m in self.layers.items():
            pair = [history[id(p)][1] for p in (m.up,m.down)]
            if not all(len(row)==self.window for row in pair):
                raise RuntimeError("incomplete observation window")
            a,b = _gram(pair,0,2)
            c,d = _gram(pair,1,2)
            scale = self.policy=="scale"
            r = _orientation(a,b,self.ridge,self.limit,scale)
            gains[name] = _gain(c,d,r)
            if self.policy=="drift" and gains[name]<=self.threshold:
                continue
            r = _orientation(a+c,b+d,self.ridge,self.limit,scale)
            recent = history if self.state=="window" else None
            actions.extend(_migrate(self.optimizer,self.groups,m,r,self.state,recent))
            changed.append(name)
        _commit(self.optimizer,actions)
        return dict(step=self.n,changed=changed,gain=gains,elapsed_s=perf_counter()-begin,
                    history_bytes=sum((len(t)+1)*v.numel()*v.element_size() for v,t in history.values()))
