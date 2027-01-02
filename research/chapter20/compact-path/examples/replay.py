"""Check all 480 losses and final weights on the larger paired compact runs."""
import argparse
from hashlib import sha256
import json
from pathlib import Path

import torch
from torch.nn import functional as F

from examples import large as lm
from examples.long_prefix import CUT,TOTAL,draw,optimizer,step
from examples.long_text import LongCorpus
from examples.long_run import compact
from examples.starts import digest
from examples.model import reload_model
from wittstep import suffix_logits


def loss(model,batch):
    x,y = batch
    z = suffix_logits(model,x,lm.SPAN)
    return F.cross_entropy(z.flatten(0,1),y.flatten())


def run(c,s):
    record = json.loads(Path(f"results/long-run-{s}.json").read_text())
    ref = record["runs"]["floor"]
    path = Path(f"dist/long-prefix-{s}.pt")
    assert sha256(path.read_bytes()).hexdigest()==record["initial"]
    start,tok = reload_model(path)
    assert tok==record["tokenizer"]==c.metadata["tokenizer"]
    m,plan = compact(start,c,s)
    assert plan["plan"]==record["stats"]["plan"]
    g = torch.Generator().manual_seed(s+1000)
    h = sha256()
    for _ in range(CUT):
        draw(c,g,h)
    assert h.hexdigest()==record["prefix"]
    h = sha256()
    opt = optimizer(m)
    losses = []
    for j in range(CUT,TOTAL):
        b = draw(c,g,h)
        losses.append(step(m,opt,b,j,loss_fn=loss))
        if (j+1)%80==0:
            print(s,j+1,"differences",sum(a!=b for a,b in zip(losses,ref["loss"])),flush=True)
    assert h.hexdigest()==record["windows"]
    path = Path(f"dist/long-floor-{s}.pt")
    assert sha256(path.read_bytes()).hexdigest()==ref["checkpoint"]
    previous,tok2 = reload_model(path)
    assert tok==tok2
    final = lm.evaluate(m.eval(),c)
    row = dict(seed=s,initial=record["initial"],prefix=record["prefix"],windows=h.hexdigest(),
               reference=ref["checkpoint"],previous=digest(previous),current=digest(m),
               losses=losses,final=final)
    lm.write(row,f"results/replay-{s}.json")
    print(s,row["previous"]==row["current"],final==ref["final"],flush=True)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",nargs="+",type=int,default=[35,58,81])
    args = cli.parse_args()
    torch.set_num_threads(1)
    data = LongCorpus()
    for seed in args.seeds:
        run(data,seed)
