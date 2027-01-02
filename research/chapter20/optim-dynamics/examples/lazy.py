"""Compare whole-step and optimizer timings on paired nanochat continuations."""
import argparse
from copy import deepcopy
from hashlib import sha256
import json
import math
from pathlib import Path
from time import perf_counter

import torch
from examples import large as lm
from examples.model import reload_model,REVISION
from examples.starts import digest
from wittdyn.lazy import LazyEmbeddings


def moment_digest(model,state):
    h = sha256()
    for name,p in model.named_parameters():
        h.update(name.encode())
        for tensor in state[p]:
            h.update(tensor.detach().numpy().tobytes())
    return h.hexdigest()


def moments(opt):
    return {p:(s["exp_avg"],s["exp_avg_sq"]) for p,s in opt.state.items()}


def run(seed,src,c,n):
    path = Path(f"dist/{src}-{seed}.pt")
    m,tok = reload_model(path)
    assert tok==c.metadata["tokenizer"]
    m.train()
    models = [m,deepcopy(m)]
    t = perf_counter()
    lazy = LazyEmbeddings(models[1])
    setup_s = perf_counter()-t
    opts = [torch.optim.AdamW(params,lr=lm.LR,weight_decay=.01)
            for params in (m.parameters(),lazy.other_parameters)]
    records = [dict(step_ms=[],optimizer_ms=[],loss=[],norm=[]) for _ in models]
    gen = torch.Generator().manual_seed(seed+1000)
    stream = sha256()
    counts = []
    seen = set()
    report = dict(seed=seed,revision=REVISION,source=src,tokenizer=tok,
                  corpus=c.metadata["sha256"],checkpoint=sha256(path.read_bytes()).hexdigest(),
                  initial=digest(m),setup_s=setup_s,
                  tables=dict(zip(lazy.tables,lazy.widths)),vocab=lazy.size,
                  params=sum(p.numel() for p in m.parameters()))
    for j in range(lm.CUT+n):
        b = c.batch(lm.BATCH,gen)
        if j<lm.CUT:
            continue
        for x in b:
            stream.update(x.numpy().tobytes())
        ids = set(b[0].flatten().tolist())
        seen.update(ids)
        counts.append([len(ids),len(seen)])
        lr = lm.LR*min((j+1)/30,1)*(.55+.45*math.cos(math.pi*j/lm.TOTAL))
        for a in (j%2,1-j%2):
            net,opt,r = models[a],opts[a],records[a]
            t = perf_counter()
            net.zero_grad(set_to_none=True)
            opt.param_groups[0]["lr"] = lr
            t1 = perf_counter()
            if a:
                lazy.prepare(b[0])
            pre = perf_counter()-t1
            loss = lm.loss(net,b)
            loss.backward()
            norm = torch.nn.utils.clip_grad_norm_(net.parameters(),1.,error_if_nonfinite=True)
            t1 = perf_counter()
            opt.step()
            if a:
                lazy.step(lr,verify=False)
            end = perf_counter()
            r["step_ms"].append((end-t)*1000)
            r["optimizer_ms"].append((end-t1+pre)*1000)
            r["loss"].append(loss.detach().item())
            r["norm"].append(norm.item())
        if (j+1-lm.CUT)%8==0:
            print(src,seed,j+1,records[0]["loss"][-1],records[1]["loss"][-1],flush=True)
    before = lazy.work.copy()
    t = perf_counter()
    tables = lazy.flush()
    flush_ms = 1000*(perf_counter()-t)
    state = moments(opts[1])
    state.update({lazy.tables[name]:pair for name,pair in tables.items()})
    for i,net in enumerate(models):
        records[i].update(final=digest(net),
                          moments=moment_digest(net,state if i else moments(opts[0])))
    report.update(windows=stream.hexdigest(),counts=counts,work=before,flushed=lazy.work,
                  flush_ms=flush_ms,reference=records[0],replay=records[1])
    name = f"results/lazy-{src}-{seed}.json"
    Path(name).write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    print(name,{k:records[0][k]==records[1][k] for k in ("loss","norm","final","moments")},
          flush=True)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",nargs="+",type=int,default=[35,58,81])
    cli.add_argument("--steps",type=int,default=32)
    args = cli.parse_args()
    torch.set_num_threads(1)
    c = lm.corpus()
    for s in args.seeds:
        for src in ("start","large-prefix"):
            run(s,src,c,args.steps)
