"""Isolate optimizer arithmetic using identical recorded-in-memory gradients."""
from copy import deepcopy
import torch
from torch.nn import functional as F
from examples.train import schedule,load
from examples import large as lm
from examples.frames import apply
from wittdyn import StreamAdamW
from wittdyn.partition import partition_adamw


def replay(c,s):
    m,_,cut,total,_,_,trace,_ = load(c,s,"compact")
    a,b = deepcopy(m),deepcopy(m)
    d = deepcopy(m)
    nets = (m,a,b,d)
    opts = (torch.optim.AdamW(m.parameters()),torch.optim.AdamW(a.parameters(),fused=True),
            StreamAdamW(b.parameters()),partition_adamw(d.parameters()))
    gen = torch.Generator().manual_seed(s+1000)
    first = {"fused":{},"stream":{},"partition":{}}
    for j in range(cut+20):
        x,y = c.batch(4,gen)
        if j<cut:
            continue
        opts[0].zero_grad(set_to_none=True)
        z = apply(m,x)
        loss = F.cross_entropy(z.flatten(0,1),y.flatten())
        assert float(loss.detach())==trace[j-cut]
        loss.backward()
        torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True)
        for p,q,r,t in zip(*(n.parameters() for n in nets)):
            q.grad,r.grad,t.grad = p.grad.clone(),p.grad.clone(),p.grad.clone()
        for o in opts:
            for group in o.param_groups:
                group["lr"] = schedule(j,total)
            o.step()
        for key,n,opt in zip(("fused","stream","partition"),nets[1:],opts[1:]):
            for (name,p),q in zip(m.named_parameters(),n.parameters(),strict=True):
                for field in ("weight","exp_avg","exp_avg_sq","step"):
                    if field in first[key]:
                        continue
                    u,v = ((p,q) if field=="weight" else
                           (opts[0].state[p][field],opt.state[q][field]))
                    if not torch.equal(u,v):
                        first[key][field] = dict(at=j-cut+1,parameter=name,size=p.numel(),
                            count=int((u!=v).sum()),gap=float((u.detach()-v.detach()).abs().max()))
    lm.write(dict(seed=s,steps=20,first=first),f"results/check-{s}.json")
    print(s,first,flush=True)


if __name__=="__main__":
    torch.set_num_threads(1)
    data = lm.corpus()
    for s in (35,58,81):
        replay(data,s)
