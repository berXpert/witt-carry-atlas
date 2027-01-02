"""Replay fixed continuations with identical gradients-to-update conventions."""
import argparse
from hashlib import sha256
import json
import math
from pathlib import Path
from time import perf_counter

import torch
from torch.nn import functional as F
from examples import large as lm
from examples.starts import digest,SEEDS
from examples.model import reload_model,save_model
from wittstep import suffix_logits
from wittdyn.stream import StreamAdamW
from wittdyn.partition import partition_adamw


def read(name):
    return json.loads(Path(f"results/{name}.json").read_text())


def schedule(j,total):
    return .0015*min((j+1)/30,1)*(.55+.45*math.cos(math.pi*j/total))


def load(c,s,kind):
    if kind=="wiki":
        from examples.fit import compact
        old = read(f"long-run-{s}")
        path = Path(f"dist/long-prefix-{s}.pt")
        assert sha256(path.read_bytes()).hexdigest()==old["initial"]
        source,tok = reload_model(path)
        m,plan = compact(source,c,s)
        assert plan["plan"]==old["stats"]["plan"]
        ref = read(f"replay-{s}")
        assert ref["windows"]==old["windows"]
        return m,tok,240,720,ref["windows"],ref["current"],ref["losses"],ref["final"]
    ref = read("previous")["rows"][str(s)]
    if kind=="dense":
        path = Path(f"dist/large-prefix-{s}.pt")
        assert sha256(path.read_bytes()).hexdigest()==ref["initial_sha256"]
        m,tok = reload_model(path)
        return m,tok,120,360,ref["windows"],read("paired-dense-35")["original"] if s==35 else None,[],ref["dense"]
    m,tok = reload_model(f"dist/start-{s}.pt")
    old = read(f"run-full-{s}")
    assert digest(m)==old["initial"] and ref["windows"]==old["windows"]
    return m,tok,120,360,ref["windows"],old["digest"],old["losses"],old["final"]


def train(c,s,kind,storage):
    m,tok,cut,total,windows,reference,trace,baseline = load(c,s,kind)
    assert tok==c.metadata["tokenizer"]
    m.train()
    opt = (partition_adamw(m.parameters(),lr=lm.LR) if storage=="partition" else
           torch.optim.AdamW(m.parameters(),lr=lm.LR,weight_decay=.01,fused=True)
           if storage=="fused" else StreamAdamW(m.parameters(),lr=lm.LR,storage=storage))
    gen = torch.Generator().manual_seed(s+1000)
    h = sha256()
    losses = []
    t0 = perf_counter()
    for j in range(total):
        x,y = c.batch(4,gen)
        if j<cut:
            continue
        for t in (x,y):
            h.update(t.numpy().tobytes())
        opt.zero_grad(set_to_none=True)
        for group in opt.param_groups:
            group["lr"] = schedule(j,total)
        z = suffix_logits(m,x,64)
        loss = F.cross_entropy(z.flatten(0,1),y.flatten())
        loss.backward()
        torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True)
        opt.step()
        losses.append(float(loss.detach()))
        if (j+1)%40==0:
            print(s,kind,storage,j+1,round(losses[-1],5),"mismatch",
                  sum(a!=b for a,b in zip(losses,trace)),round(perf_counter()-t0,2),flush=True)
    elapsed = perf_counter()-t0
    assert h.hexdigest()==windows
    moments = [v for state in opt.state.values() for k,v in state.items() if k!="step"]
    assert all(v.isfinite().all() for v in moments)
    final = lm.evaluate(m.eval(),c)
    out = dict(seed=s,kind=kind,storage=storage,program=getattr(opt,'program',None),windows=windows,
               digest=digest(m),prior=reference,losses=losses,seconds=elapsed,
               moment_bytes=sum(v.numel()*v.element_size() for v in moments),
               baseline=baseline,final=final)
    lm.write(out,f"results/train-{kind}-{storage}-{s}.json")
    print("final",s,kind,storage,out["digest"]==reference,final==baseline,final["test"]["ppl"],flush=True)
    if s==35 and kind=="compact":
        save_model(m,tok,f"dist/model-{storage}-35.pt",read("previous")["rows"]["35"]["ranks"])


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",type=int,nargs="+")
    cli.add_argument("--storage",nargs="+",choices=("fp32","rms16","raw16","fused","partition"),default=["fp32"])
    cli.add_argument("--kind",choices=("wiki","compact","dense"),default="compact")
    args = cli.parse_args()
    torch.set_num_threads(1)
    if args.kind=="wiki":
        from examples.long_text import LongCorpus
        c = LongCorpus()
    else:
        c = lm.corpus()
    for s in args.seeds or (SEEDS[:3] if args.kind=="wiki" else SEEDS):
        for storage in args.storage:
            train(c,s,args.kind,storage)
