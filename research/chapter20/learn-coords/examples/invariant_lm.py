"""Study compatible Q/K/V input spans on the same operator and training budget."""
from argparse import ArgumentParser
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
from time import perf_counter

import torch
from torch import nn

from examples.model import Corpus, evaluate, inputs, reload_model, replace, train, REVISION
from wittlearn.invariant import fit_invariants, fit_shared_inputs
from wittplan import fit_projections, rebalance_projections_


def names():
    return [f"transformer.h.{i}.attn.c_{q}" for i in range(4) for q in "qkv"]


class Part(nn.Module):
    """Use the original three nanochat call sites, sharing parameters by identity."""
    def __init__(self,bank,j):
        super().__init__()
        self.bank = bank
        self.j = j

    def forward(self,x):
        return self.bank(x,self.j)


@torch.no_grad()
def capture(model,batches):
    cache = [[] for _ in range(4)]
    hooks = []
    try:
        for j,b in enumerate(model.transformer.h):
            hooks.append(b.attn.c_q.register_forward_pre_hook(
                lambda m,x,j=j:cache[j].append(x[0].reshape(-1,192))))
        for x in batches:
            model(x)
    finally:
        for h in hooks:
            h.remove()
    return [torch.cat(xs) for xs in cache]


@torch.no_grad()
def candidate(mode,teacher,weights,data,probe,seed):
    paths = names()
    if mode=="previous":
        model,info = fit_projections(teacher,paths,data,probe,4*192**2,method="energy",rank_step=8)
        rebalance_projections_(model)
        return model,info.ranks
    if mode=="dense":
        return teacher,{}
    if mode=="invariant":
        bank,err = fit_invariants(weights,4,filter_steps=160,iterations=56,seed=seed,max_error=None)
        blocks = [Part(bank,j) for j in range(12)]
    else:
        samples = capture(teacher,data) if "act" in mode else [None]*4
        blocks = []
        for w,x in zip(weights.split(3),samples):
            shared = mode.startswith("shared")
            for ws in w.split(3 if shared else 1):
                bank = fit_shared_inputs(ws,48 if shared else 32,inputs=x)
                blocks += [Part(bank,j) for j in range(len(ws))]
    model = deepcopy(teacher)
    for name,mod in zip(paths,blocks):
        replace(model,name,mod)
    return model.eval(),{}


@torch.no_grad()
def discrepancy(teacher,student,probe,xs):
    losses = []
    for j,name in enumerate(names()):
        x = xs[j//3]
        y = teacher.get_submodule(name)(x)
        z = student.get_submodule(name)(x)
        losses.append(float((y-z).norm()/y.norm()))
    target = teacher(probe)
    return dict(activation_errors=losses,
                logit_error=float((target-student(probe)).norm()/target.norm()))


def run(seed,modes):
    c = Corpus()
    path = Path(f"dist/scale-900-{seed}.pt")
    teacher,alphabet = reload_model(path)
    assert c.alphabet==alphabet
    weights = torch.stack([teacher.get_submodule(p).weight.detach() for p in names()])
    gen = torch.Generator().manual_seed(seed+4000)
    data = [inputs(*c.batch(16,gen)[:2]) for _ in range(16)]
    probe = inputs(*c.batch(32,gen)[:2])
    xs = capture(teacher,[probe])
    info = dict(seed=seed,corpus=c.sha256,revision=REVISION,checkpoint=sha256(path.read_bytes()).hexdigest())
    for mode in modes:
        print(seed,mode,flush=True)
        start = perf_counter()
        model,ranks = candidate(mode,teacher,weights,data,probe,seed)
        row = dict(info,mode=mode,ranks=ranks,setup_s=perf_counter()-start)
        row.update(discrepancy(teacher,model,probe,xs))
        row["initial"] = evaluate(model,c)
        row["state_elements"] = sum(t.numel() for t in (*model.parameters(),*model.buffers()))
        row["qkv_elements"] = sum(t.numel() for t in {id(t):t for p in names()
                                   for t in (*model.get_submodule(p).parameters(),
                                             *model.get_submodule(p).buffers())}.values())
        assert row["qkv_elements"]<=(12 if mode=="dense" else 4)*192**2
        print(seed,mode,row["initial"],flush=True)
        if mode in ("previous","shared-act","independent-act"):
            row["train"] = train(model,c,seed+8000,300,.001)
            row["final"] = evaluate(model,c)
            print(seed,mode,"final",row["final"],flush=True)
        Path(f"results/invariant-lm-{mode}-{seed}.json").write_text(json.dumps(row,indent=2)+"\n")


if __name__=="__main__":
    parser = ArgumentParser()
    parser.add_argument("--seeds",type=int,nargs="+",default=[35,58,81])
    parser.add_argument("--modes",nargs="+",default=["dense","invariant","shared","independent",
                                                     "shared-act","independent-act","previous"])
    args = parser.parse_args()
    torch.set_num_threads(1)
    for seed in args.seeds:
        run(seed,args.modes)
