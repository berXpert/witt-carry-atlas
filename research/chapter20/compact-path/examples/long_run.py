"""Larger, longer upstream nanochat over WikiText-2 with interleaved paired steps."""
import argparse
from dataclasses import asdict
from hashlib import sha256
import json
import math
from pathlib import Path
from statistics import mean
from time import perf_counter

import torch
from examples import large as lm
from examples.long_prefix import BATCH,CUT,TOTAL,DEPTH,draw,optimizer,step
from examples.long_text import LongCorpus
from examples.model import save_model,reload_model
from wittpath.budget import fit_blocks
from wittlearn import discover_coordinates


def compact(model,c,s,global_only=False):
    groups = {k:k.split(".")[2] for k,m in model.named_modules()
              if k.startswith("transformer.h.") and k.endswith((".c_q",".c_k",".c_v",".c_fc",".c_proj"))}
    assert len(groups)==6*DEPTH
    g = torch.Generator().manual_seed(s+4000)
    data = [c.batch(BATCH,g)[0] for _ in range(16)]
    probe = c.batch(2*BATCH,g)[0]
    start = perf_counter()
    fit = fit_blocks(model,groups,data,probe,seed=s+5000,rank_step=16,probes=4,
                     select=lambda z:z[:,-lm.SPAN:])
    ceiling = sum(model.get_submodule(k).weight.numel() for k in groups)//2
    global_plan = fit.plan(ceiling)
    spend = global_plan.parameters
    minimum = math.ceil(spend/(2*DEPTH))
    plan = fit.plan(spend,minimum=dict.fromkeys(groups.values(),minimum),exact=True)
    if global_only:
        from wittalgebra.observe import allocate_ranks
        reference = allocate_ranks(fit.paths,ceiling,
                                   losses={k:fit.losses[k[0]] for k in fit.paths})
        assert {k[0]:r for k,r in reference.items()}==global_plan.ranks
        plan = global_plan
        minimum = 0
    initial = fit.compact(plan)
    fit_s = perf_counter()-start
    print(s,"floor",minimum,plan.per_block,round(fit_s,2),flush=True)
    del fit
    g = torch.Generator().manual_seed(s+12000)
    batches = [c.batch(BATCH,g) for _ in range(12)]
    start = perf_counter()
    student,info = discover_coordinates(initial,lm.loss,batches,methods=("axes",))
    axes_s = perf_counter()-start
    sample = c.batch(BATCH,torch.Generator().manual_seed(s+15000))[0]
    with torch.no_grad():
        z = model(sample)
        y = initial(sample)
        pred = student(sample)
        shifted = float((pred-y).norm()/y.norm())
        teacher = float((pred-z).norm()/z.norm())
        assert shifted<1e-5
    stats = dict(minimum=minimum,ceiling=ceiling,global_plan=asdict(global_plan),plan=asdict(plan),
                 fit_s=fit_s,axes_s=axes_s,axes_shift=shifted,teacher_shift=teacher,axes=asdict(info))
    return student,stats


@torch.no_grad()
def checkpoint(m,c):
    m.eval()
    # Use a common, evenly spaced validation panel (one quarter of the final sample).
    starts = c.starts("valid")[::4]
    nats = 0.
    for a in starts.split(8):
        b = c._rows("valid",a)
        nats += float(lm.loss(m,b))*b[1].numel()
    m.train()
    return math.exp(nats/(len(starts)*c.span))


def run(c,s,global_only=False):
    path = Path(f"dist/long-prefix-{s}.pt")
    meta = json.loads(Path(f"results/long-prefix-{s}.json").read_text())
    assert meta["digest"]==sha256(path.read_bytes()).hexdigest()
    dense,tok = reload_model(path)
    assert tok==meta["tokenizer"]==c.metadata["tokenizer"]
    gen = torch.Generator().manual_seed(s+1000)
    h = sha256()
    for _ in range(CUT):
        draw(c,gen,h)
    assert h.hexdigest()==meta["windows"]
    student,stats = compact(dense,c,s,global_only)
    models = {"global":student} if global_only else {"dense":dense,"floor":student}
    if global_only:
        prior = json.loads(Path(f"results/long-run-{s}.json").read_text())
        assert prior["stats"]["global_plan"]==stats["plan"]
        assert prior["initial"]==meta["digest"]
    opts = {k:optimizer(m) for k,m in models.items()}
    records = {k:dict(seconds=[],loss=[],panel={CUT:checkpoint(m,c)}) for k,m in models.items()}
    print(s,"initial panel",*[round(r["panel"][CUT],3) for r in records.values()],flush=True)
    windows = sha256()
    for j in range(CUT,TOTAL):
        b = draw(c,gen,windows)
        order = tuple(models)
        for k in (order if j%2==0 else order[::-1]):
            start = perf_counter()
            v = step(models[k],opts[k],b,j)
            records[k]["seconds"].append(perf_counter()-start)
            records[k]["loss"].append(v)
        if (j+1)%40==0:
            print(s,j+1,*[(round(mean(r["loss"][-40:]),4),round(sum(r["seconds"]),2))
                          for r in records.values()],flush=True)
        if (j+1)%120==0:
            for k,m in models.items():
                records[k]["panel"][j+1] = checkpoint(m,c)
            print(s,j+1,"panel",*[round(r["panel"][j+1],3) for r in records.values()],flush=True)
    del opts
    for k,m in models.items():
        m.zero_grad(set_to_none=True)
        final = lm.evaluate(m.eval(),c)
        dest = Path(f"dist/long-{k}-{s}.pt")
        save_model(m,tok,dest,None if k=="dense" else stats["plan"]["ranks"])
        again,ident = reload_model(dest)
        assert ident==tok
        with torch.no_grad():
            x = c.batch(2,torch.Generator().manual_seed(s+7200))[0]
            assert torch.equal(m(x),again(x))
        del again
        records[k].update(final=final,checkpoint=sha256(dest.read_bytes()).hexdigest())
        print(s,k,final,flush=True)
    out = dict(seed=s,revision=meta["revision"],initial=meta["digest"],prefix=meta["windows"],
               tokenizer=tok,windows=windows.hexdigest(),stats=stats,runs=records)
    key = "global" if global_only else "run"
    if global_only:
        assert prior["windows"]==out["windows"]
    lm.write(out,f"results/long-{key}-{s}.json")


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",nargs="+",type=int,default=[35,58,81])
    cli.add_argument("--global-only",action="store_true",help="global rank control, after both main runs")
    args = cli.parse_args()
    torch.set_num_threads(1)
    windows = LongCorpus()
    for seed in args.seeds:
        run(windows,seed,args.global_only)
