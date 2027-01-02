"""Switch execution coordinates from optimizer history and audit canonical state."""
import argparse
from copy import deepcopy
from hashlib import sha256
from time import perf_counter
import torch
from torch.nn import functional as F
from examples import large as lm
from examples.train import schedule,load
from examples.starts import digest
from wittstep import suffix_logits
from wittdyn.frame import discover_frame
from wittdyn.stream import StreamAdamW


def apply(m,x):
    return suffix_logits(m,x,64)


def compare(model,control,opts,field=None):
    for p,q in zip(model.parameters(),control.parameters(),strict=True):
        if field=="grad":
            a,b = p.grad,q.grad
        elif field:
            a,b = opts[0].state[p][field],opts[1].state[q][field]
        else:
            a,b = p,q
        if not torch.equal(a,b):
            return False
    return True


def record(frame,offset):
    s = torch.cat(list(frame.scales.values()))
    return dict(offset=offset,before=frame.before,after=frame.after,axes=s.numel(),
                changed=int((s!=1).sum()),low=float(s.min()),high=float(s.max()))


def run(c,s):
    m,_,cut,total,windows,ref,trace,baseline = load(c,s,"compact")
    m.train()
    opt = StreamAdamW(m.parameters(),lr=.0015)
    nets = {"transport":(m,opt)}
    if s==35:
        old = deepcopy(m)
        nets["original"] = (old,torch.optim.AdamW(old.parameters(),lr=.0015))
        opts = (opt,nets["original"][1])
    same = dict(logits=0,loss=0,grad=0,clip=0,weights=0,exp_avg=0,exp_avg_sq=0,step=0)
    changes = []
    gen = torch.Generator().manual_seed(s+1000)
    stream = sha256()
    history = {k:[] for k in ("transport","ordinary")}
    frame = None
    start = perf_counter()
    for j in range(total):
        x,y = c.batch(4,gen)
        if j<cut:
            continue
        for a in (x,y):
            stream.update(a.numpy().tobytes())
        if j-cut in (16,64,128,192):
            frame = discover_frame(m,opt)
            changes.append(record(frame,j-cut))
            if j-cut==16:
                # Same starting product and exactly the same previous Adam values.
                # Apply them to permanently re-expressed weights as a negative control.
                other = frame.export(m)
                ordinary = StreamAdamW(other.parameters())
                ordinary.load_state_dict(deepcopy(opt.state_dict()))
                nets["ordinary"] = (other,ordinary)
                with torch.no_grad():
                    assert torch.equal(apply(m,x),apply(other,x))
        scores = {}
        for k,(net,optimizer) in nets.items():
            optimizer.param_groups[0]["lr"] = schedule(j,total)
            optimizer.zero_grad(set_to_none=True)
            z = (frame.call(net,x,forward=apply) if k=="transport" and frame is not None
                 else apply(net,x))
            loss = F.cross_entropy(z.flatten(0,1),y.flatten())
            loss.backward()
            if k in history:
                history[k].append(float(loss.detach()))
            scores[k] = (z.detach(),loss.detach())
        if s==35:
            same["grad"] += int(compare(m,old,opts,"grad"))
            for i,k in enumerate(("logits","loss")):
                same[k] += int(torch.equal(scores["transport"][i],scores["original"][i]))
        for net,optimizer in nets.values():
            torch.nn.utils.clip_grad_norm_(net.parameters(),1.,error_if_nonfinite=True)
            optimizer.step()
        if s==35:
            same["clip"] += int(compare(m,old,opts,"grad"))
            same["weights"] += int(compare(m,old,opts))
            for k in ("exp_avg","exp_avg_sq","step"):
                same[k] += int(compare(m,old,opts,k))
        if (j+1)%40==0:
            print(s,j+1,same if s==35 else "",round(perf_counter()-start,1),
                  sum(a!=b for a,b in zip(history["transport"],trace)),flush=True)
    assert stream.hexdigest()==windows
    scores = {k:lm.evaluate(nets[k][0].eval(),c) for k in history}
    row = dict(seed=s,windows=windows,history=history,events=changes,
               same=same if s==35 else None,reference=ref,digest=digest(m),
               final=scores,prior=baseline)
    lm.write(row,f"results/frame-{s}.json")
    print(s,digest(m)==ref,*(v["test"]["ppl"] for v in scores.values()),flush=True)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",nargs="+",type=int,default=[35,58,81])
    torch.set_num_threads(1)
    c = lm.corpus()
    for s in cli.parse_args().seeds:
        run(c,s)
