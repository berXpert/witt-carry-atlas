"""Matched nanochat continuation after the step-300 coordinate intervention."""
import argparse
from dataclasses import asdict
from hashlib import sha256
import json
import math
from pathlib import Path
from time import perf_counter

import torch
from torch.nn import functional as F
from wittrank import Corpus
from wittlearn import discover_coordinates
from wittmove.rank import redistribute_ranks_
from wittmove.transport import EvolvingBasis
from examples.model import inputs,logits,evaluate,reload_model,save_model,REVISION


def loss(m,batch):
    x,y,t = batch
    return F.cross_entropy(logits(m,inputs(x,y)).flatten(0,1),t.flatten())


def fit(m,c,seed,total,lr,start,offset,args,records):
    m.train()
    opt = torch.optim.AdamW(m.parameters(),lr=lr,weight_decay=.01)
    controller = EvolvingBasis(m,opt,policy="drift") if args.policy=="coupled" else None
    gen = torch.Generator().manual_seed(seed)
    digest = sha256()
    trace = []
    recent = []
    begin = perf_counter()
    for step in range(total):
        x,y,t = batch = c.batch(16,gen)
        digest.update(torch.cat((x,t),dim=1).byte().numpy().tobytes())
        if step<start:
            continue
        opt.param_groups[0]["lr"] = lr*min((step+1)/40,1)*(.55+.45*math.cos(math.pi*step/total))
        opt.zero_grad(set_to_none=True)
        v = loss(m,batch)
        v.backward()
        torch.nn.utils.clip_grad_norm_(m.parameters(),1.)
        if controller is not None and step+1<total:
            controller.observe()
        opt.step()
        event = controller.update() if controller is not None and step+1<total else None
        recent = (recent+[batch])[-4:]
        if (step+1)%100==0:
            assert torch.isfinite(v)
            trace.append(float(v.detach()))
            if step+1<total and args.policy!="static":
                n = offset+step+1
                m.eval()
                opt.zero_grad(set_to_none=True)
                guard = inputs(*recent[-2][:2])
                fresh = inputs(*recent[-1][:2])
                with torch.no_grad():
                    old = m(fresh)
                begin_edit = perf_counter()
                report = redistribute_ranks_(m,opt,loss,recent[:2],lambda z:z(guard),
                          policy="transfer" if controller is not None else args.policy,max_move=args.cap,min_rank=8,
                          max_error=args.tol,seed=seed+n+70000)
                elapsed = perf_counter()-begin_edit
                with torch.no_grad():
                    discrepancy = float((m(fresh)-old).norm()/old.norm())
                records.append(dict(step=n,update=asdict(report),check=discrepancy,seconds=elapsed))
                if controller is not None:
                    # A rank edit installs new Parameter objects. The observation
                    # window was just consumed. Start a new window on the new IDs.
                    assert event is not None
                    records[-1]["basis"] = event
                    controller = EvolvingBasis(m,opt,policy="drift")
                assert report.relative_error<=args.tol
                assert sum(p.numel() for p in m.parameters())==934018-sum(
                    e["update"]["released_scalars"] for e in records)
                print(seed,n,[k for _,_,k,_ in report.moves],report.relative_error,discrepancy,elapsed,flush=True)
                m.train()
    m.eval()
    return dict(seconds=perf_counter()-begin,trace=trace,windows=digest.hexdigest())


def run(seed,args):
    c = Corpus()
    label = f"rank-{args.policy}-{args.cap}-{seed}"
    source = Path(f"dist/initial-300-50-{seed}.pt")
    model,abc = reload_model(source)
    assert c.alphabet==abc
    generator = torch.Generator().manual_seed(seed+12000)
    cal = [c.batch(16,generator) for _ in range(12)]
    m,metadata = discover_coordinates(model,loss,cal,methods=("axes",))
    records = []
    ranks = torch.load(source,weights_only=True)["ranks"]
    row = dict(seed=seed,policy=args.policy,cap=args.cap,tolerance=args.tol,corpus=c.sha256,
               revision=REVISION,initial_sha256=sha256(source.read_bytes()).hexdigest(),
               initial_ranks=ranks,axes_report=asdict(metadata))
    row["middle_train"] = fit(m,c,seed+1000,900,.003,300,0,args,records)
    row["train"] = fit(m,c,seed+8000,300,.001,0,900,args,records)
    row["records"] = records
    row["ranks"] = {n:len(m.get_submodule(n).down) for n in ranks}
    dest = Path(f"dist/{label}.pt")
    save_model(m,abc,dest,row["ranks"])
    restored,_ = reload_model(dest)
    sample = torch.arange(32).view(1,32)
    torch.testing.assert_close(m(sample),restored(sample),rtol=0,atol=0)
    row["final"] = evaluate(restored,c)
    assert row["final"]["params"]==934018-sum(e["update"]["released_scalars"] for e in records)
    Path(f"results/{label}.json").write_text(json.dumps(row,indent=2,allow_nan=False)+"\n")
    print(label,row["final"],flush=True)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",type=int,nargs="+",default=(35,58,81))
    cli.add_argument("--policy",choices=("transfer","local","random","static","coupled","release"),default="transfer")
    cli.add_argument("--cap",type=int,default=8)
    cli.add_argument("--tol",type=float,default=.02)
    args = cli.parse_args()
    torch.set_num_threads(1)
    for s in args.seeds:
        run(s,args)
