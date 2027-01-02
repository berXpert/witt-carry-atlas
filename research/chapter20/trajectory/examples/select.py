"""Use training-only trajectory matches to select among equal-sized compact students."""
import argparse
from dataclasses import asdict
from hashlib import sha256
from pathlib import Path
import json
from time import perf_counter

import torch
from torch.nn import functional as F
from examples import large as lm
from examples.trajectory import digest
from examples.model import reload_model
from wittlearn import discover_coordinates
from wittpath.budget import fit_blocks
from wittpath.selection import select_path


def batchset(c,s,n):
    gen = torch.Generator().manual_seed(s)
    return [c.batch(lm.BATCH,gen) for _ in range(n)]


def main(c,s):
    start = perf_counter()
    meta = json.loads(Path("results/budget-controls.json").read_text())["rows"][str(s)]
    path = Path(f"dist/large-prefix-{s}.pt")
    assert sha256(path.read_bytes()).hexdigest()==meta["initial_sha256"]
    teacher,tok = reload_model(path)
    assert tok==c.metadata["tokenizer"]
    gen = torch.Generator().manual_seed(s+4000)
    groups = {name:name.split(".")[2] for name,_ in teacher.named_modules() if name in meta["ranks"]}
    data = [c.batch(lm.BATCH,gen)[0] for _ in range(16)]
    probe = c.batch(2*lm.BATCH,gen)[0]
    fit = fit_blocks(teacher,groups,data,probe,seed=s+5000,select=lambda z:z[:,-lm.SPAN:])
    spend = meta["selected"]
    models,ranks,starts = {},{},{}
    cal = batchset(c,s+12000,12)
    for label,pct in (("global",0),("floor50",50),("floor90",90)):
        plan = fit.plan(spend,minimum=dict.fromkeys(groups.values(),(spend*pct+599)//600),exact=True)
        student,_ = discover_coordinates(fit.compact(plan),lm.loss,cal,methods=("axes",))
        if label=="global":
            assert plan.ranks==meta["ranks"]
            assert digest(student)==digest(reload_model(f"dist/large-student-{s}.pt")[0])
        models[label] = student.train()
        ranks[label] = plan.ranks
        starts[label] = digest(student)
    setup = perf_counter()-start
    trial = batchset(c,s+39000,12)
    unseen = batchset(c,s+40000,2)
    x,y = (torch.cat(v,0) for v in zip(*unseen))
    def logits(m):
        return m(x)[:,-lm.SPAN:]
    def loss(m):
        return F.cross_entropy(logits(m).flatten(0,1),y.flatten())
    def advance(m,opt,b,j):
        lm.update(m,opt,b,lm.CUT+j-1,None)
    t = perf_counter()
    selection = select_path(teacher.train(),models,batches=trial,advance=advance,
                            optimizer=lambda m:torch.optim.AdamW(m.parameters(),lr=lm.LR,weight_decay=.01),
                            probe=logits,score=loss,center=True)
    elapsed = perf_counter()-t
    row = dict(seed=s,starts=starts,ranks=ranks,selection=asdict(selection),setup_s=setup,search_s=elapsed,
               stream=sha256(b"".join(v.numpy().tobytes() for b in trial+unseen for v in b)).hexdigest())
    lm.write(row,f"results/select-{s}.json")
    print(s,selection.choice,selection.scores,elapsed,flush=True)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",nargs="+",type=int,default=[35,58,81,104,127,150])
    args = cli.parse_args()
    torch.set_num_threads(1)
    c = lm.corpus()
    for s in args.seeds:
        main(c,s)
