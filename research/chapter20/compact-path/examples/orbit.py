"""Audit real nanochat symmetries and run controlled signed-copy experiments."""
import json
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from statistics import mean,median
from time import perf_counter

import torch
from torch import nn
from wittalgebra.observe import IOProjection
from wittstep.orbits import find_orbits,fold_orbits,orbit_clip_

from examples.large import corpus,BATCH,loss,SPAN
from examples.model import reload_model,REVISION


SEEDS = (35,58,81,104,127,150)


def size(m):
    return sum(p.numel() for p in m.parameters())


def save(name,row):
    Path(f"results/orbit-{name}.json").write_text(json.dumps(row,indent=2,allow_nan=False)+"\n")


@torch.no_grad()
def scan():
    rows = []
    for tag in ("large-student","budget-50","deploy"):
        for s in (SEEDS if tag!="deploy" else SEEDS[:1]):
            path = Path(f"dist/{tag}-{s}.pt")
            model,tokenizer = reload_model(path)
            layers = {}
            t = perf_counter()
            for k,m in model.named_modules():
                if type(m) is IOProjection:
                    plan = find_orbits(m)
                    layers[k] = dict(width=len(plan.groups),saved=plan.removed,
                                     dead=int(((m.down==0).all(1)&(m.up==0).all(0)).sum()))
            elapsed = perf_counter()-t
            assert len(layers)==36
            rows.append(dict(tag=tag,seed=s,sha256=sha256(path.read_bytes()).hexdigest(),
                             tokenizer=tokenizer,params=size(model),scan_s=elapsed,layers=layers))
            print(tag,s,sum(x["width"] for x in layers.values()),
                  sum(x["saved"] for x in layers.values()),"removed",flush=True)
    save("census",dict(revision=REVISION,rows=rows))


def repeat(layer,n):
    # n copies with alternating sign. Scale each output factor by 1/n.
    signs = [(-1.)**i for i in range(n)]
    d = torch.cat([q*layer.down for q in signs])
    u = torch.cat([q*layer.up/n for q in signs],dim=1)
    return IOProjection(d,u,layer.bias,parts=layer.parts)


def widen(model):
    copy = deepcopy(model)
    for name,m in model.named_modules():
        if type(m) is IOProjection:
            prefix,key = name.rsplit(".",1)
            setattr(copy.get_submodule(prefix),key,repeat(m,2))
    return copy


def schedule(names,j):
    shift = j%len(names)
    return names[shift:]+names[:shift]


def gap(a,b):
    return float((a-b).double().norm()/b.double().norm())


def controlled(c,s,ordered=False):
    path = Path(f"dist/budget-50-{s}.pt")
    base,tok = reload_model(path)
    assert c.metadata["tokenizer"]==tok
    logical = widen(base)
    t = perf_counter()
    physical,_,layouts = fold_orbits(logical,ordered=ordered)
    conversion_s = perf_counter()-t
    assert len(layouts)==36 and all(set(r.counts)=={2} for r in layouts.values())
    assert size(physical)==size(base)
    dense,other = reload_model(f"dist/large-prefix-{s}.pt")
    assert tok==other
    models = dict(logical=logical,physical=physical,dense=dense)
    params = {k:size(m) for k,m in models.items()}
    gen = torch.Generator().manual_seed(s+88000)
    batches = [c.batch(BATCH,gen) for _ in range(24)]
    probe = c.batch(BATCH,torch.Generator().manual_seed(s+89000))[0]
    records = {k:dict(forward_ms=[],update_ms=[],loss=[],norm=[]) for k in models}
    errors = []

    @torch.no_grad()
    def measure(n):
        y = logical(probe)[:,-SPAN:]
        z = physical(probe)[:,-SPAN:]
        row = dict(step=n,gap=gap(z,y),changed=int((y.argmax(-1)!=z.argmax(-1)).sum()))
        if n==0:
            row["source_gap"] = gap(z,base(probe)[:,-SPAN:])
        errors.append(row)

    measure(0)
    with torch.no_grad():
        for j,(x,_) in enumerate(batches[:15]):
            for k in schedule(list(models),j):
                start = perf_counter()
                models[k](x)
                elapsed = 1000*(perf_counter()-start)
                if j>=3:
                    records[k]["forward_ms"].append(elapsed)
    optimizers = {k:torch.optim.AdamW(m.train().parameters(),lr=.0001,weight_decay=.01)
                  for k,m in models.items()}
    stream = sha256()
    for j,b in enumerate(batches):
        for t in b:
            stream.update(t.numpy().tobytes())
        for k in schedule(list(models),j):
            m,opt,r = models[k],optimizers[k],records[k]
            start = perf_counter()
            opt.zero_grad(set_to_none=True)
            value = loss(m,b)
            value.backward()
            if k=="physical":
                norm = orbit_clip_(m,1.)
            else:
                norm = nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True)
            opt.step()
            r["update_ms"].append(1000*(perf_counter()-start))
            r["loss"].append(value.detach().item())
            r["norm"].append(norm.item())
        if j+1 in (1,4,8,16,24):
            measure(j+1)
    arm = "ordered" if ordered else "trial"
    save(f"{arm}-{s}",dict(seed=s,revision=REVISION,source=sha256(path.read_bytes()).hexdigest(),
                           corpus=c.metadata["sha256"],tokenizer=tok,params=params,records=records,
                           windows=stream.hexdigest(),conversion_s=conversion_s,errors=errors,
                           removed=sum(p.removed for p in layouts.values())))
    print(s,params,errors,{k:round(mean(v["update_ms"]),3) for k,v in records.items()},flush=True)


def local(s,dtype):
    # Source dimensions, hidden width and physical FP32 trajectory are synthetic.
    g = torch.Generator().manual_seed(s+90000)
    def rand(n,d):
        return torch.randn(n,d,generator=g,dtype=dtype)
    m = IOProjection(rand(96,384)/384**.5,rand(1536,96)/96**.5,torch.zeros(1536,dtype=dtype))
    logical = repeat(m,4)
    physical,_,_ = fold_orbits(logical)
    models = dict(logical=logical,physical=physical,naive=m)
    optimizers = {k:torch.optim.AdamW(model.parameters(),lr=.0003) for k,model in models.items()}
    samples = {k:dict(forward_ms=[],update_ms=[],loss=[],norm=[]) for k in models}
    probe = rand(32,384)
    x = rand(256,384)
    with torch.no_grad():
        for j in range(24):
            for k in schedule(list(models),j):
                t = perf_counter()
                models[k](x)
                elapsed = 1000*(perf_counter()-t)
                if j>=6:
                    samples[k]["forward_ms"].append(elapsed)
    gaps = []
    for j in range(49):
        if j in (0,1,8,24,48):
            with torch.no_grad():
                y = logical(probe)
                gaps.append(dict(step=j,physical=gap(physical(probe),y),naive=gap(m(probe),y)))
        if j==48:
            break
        x,y = rand(256,384),rand(256,1536)
        for k in schedule(list(models),j):
            net,opt,r = models[k],optimizers[k],samples[k]
            xx = x.detach().requires_grad_()
            t = perf_counter()
            opt.zero_grad(set_to_none=True)
            value = (net(xx)-y).square().mean()
            value.backward()
            if k=="physical":
                norm = orbit_clip_(net,.025)
            else:
                norm = nn.utils.clip_grad_norm_(net.parameters(),.025,error_if_nonfinite=True)
            opt.step()
            r["update_ms"].append(1000*(perf_counter()-t))
            r["loss"].append(value.detach().item())
            r["norm"].append(norm.item())
    assert all(v>.025 for v in samples["physical"]["norm"])
    print(s,dtype,gaps[-1],{k:round(mean(v["update_ms"]),3) for k,v in samples.items()},flush=True)
    return dict(seed=s,dtype=str(dtype),samples=samples,gaps=gaps,
                params={k:size(v) for k,v in models.items()})


if __name__=="__main__":
    torch.set_num_threads(1)
    import argparse
    cli = argparse.ArgumentParser()
    cli.add_argument("--ordered-only",action="store_true")
    args = cli.parse_args()
    if args.ordered_only:
        c = corpus()
        for seed in SEEDS[:3]:
            controlled(c,seed,True)
        raise SystemExit
    scan()
    samples = [local(s,dtype) for s in SEEDS[:3] for dtype in (torch.float32,torch.float64)]
    save("factors",samples)
    c = corpus()
    for seed in SEEDS[:3]:
        controlled(c,seed)
        controlled(c,seed,True)
