"""Contrast identical initial predictions with subsequent optimizer updates."""
import argparse
from copy import deepcopy
from hashlib import sha256

import torch
from examples import large as lm
from examples.trajectory import search,step,digest
from examples.model import reload_model
from wittpath.frames import frame_model,install_,materialize


def run(c,seed):
    base,_ = reload_model(f"dist/large-student-{seed}.pt")
    base.train()
    ref = frame_model(base)
    opt = torch.optim.AdamW(ref.parameters(),lr=lm.LR,weight_decay=.01)
    gen = torch.Generator().manual_seed(seed+30000)
    cal = [c.batch(lm.BATCH,gen) for _ in range(4)]
    exponent,_,_ = search(ref,opt,cal,lm.CUT,True)
    continuous,_,_ = search(ref,opt,cal,lm.CUT,False)
    install_(ref,exponent)
    models = dict(fixed=base,power=ref,folded=materialize(ref),
                  real=install_(deepcopy(ref),continuous))
    opts = {k:torch.optim.AdamW(m.parameters(),lr=lm.LR,weight_decay=.01) for k,m in models.items()}
    batchgen = torch.Generator().manual_seed(seed+1000)
    for _ in range(lm.CUT):
        c.batch(lm.BATCH,batchgen)
    z = c.batch(lm.BATCH,torch.Generator().manual_seed(seed+33000))[0]
    result = []
    windows = sha256()
    for j in range(49):
        if j:
            b = c.batch(lm.BATCH,batchgen)
            for x in b:
                windows.update(x.numpy().tobytes())
            losses = {k:step(m,opts[k],b,lm.CUT+j-1) for k,m in models.items()}
            assert losses["power"]==losses["fixed"]
        if j not in (0,1,4,12,24,48):
            continue
        with torch.no_grad():
            outputs = {k:m(z)[:,-lm.SPAN:].double() for k,m in models.items()}
            if not j:
                original = outputs
            teacher = outputs["fixed"]
            assert torch.equal(teacher,outputs["power"])
            row = {}
            for k,y in outputs.items():
                row[k] = dict(logit_gap=float((y-teacher).norm()/teacher.norm()))
                if j:
                    a = teacher-original["fixed"]
                    b = y-original[k]
                    row[k].update(change_gap=float((b-a).norm()/a.norm()),
                                  ratio=float(b.norm()/a.norm()))
        result.append(dict(step=j,models=row))
    hashes = {k:digest(m) for k,m in models.items()}
    assert hashes["power"]==hashes["fixed"]
    lm.write(dict(seed=seed,probe=result,digests=hashes,windows=windows.hexdigest()),
             f"results/ablation-{seed}.json")
    print(seed,row,flush=True)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",type=int,nargs="+",default=[35,58,81])
    args = cli.parse_args()
    torch.set_num_threads(1)
    c = lm.corpus()
    for s in args.seeds:
        run(c,s)
