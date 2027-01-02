"""CPU study with all 50,257 GPT-2 logits and cached frozen model activations."""
import argparse
from hashlib import sha256
from pathlib import Path
from statistics import median
from time import perf_counter
import json
import math

import torch
from torch import nn
from torch.nn import functional as F
from wittlearn import discover_coordinates
from wittmove.pairs import PairwiseBasis
from wittmove.transport import EvolvingBasis
from wittmove.gpt2 import ResidualProjection,guarded_update
from examples.gpt2_prepare import ROOT,REV,SOURCE,COUNTS


STEPS = 100
BATCH = 4
RANK = 64
LR = .0001
MODES = ("dense","svd","axes","drift","periodic","svd-drift","svd-guard","svd-scale","svd-pairs")
SEEDS = (35,58,81)


def logits(cache,y):
    z = F.layer_norm(y,(y.shape[-1],),**cache["norm"])
    return F.linear(z,cache["head"])


def dense(cache):
    m = nn.Linear(cache["weight"].shape[1],len(cache["bias"]))
    m.load_state_dict({"weight":cache["weight"],"bias":cache["bias"]})
    return m.eval()


def select(cache,tag,model,rows):
    part = cache[tag]
    x = part["x"][rows].flatten(0,1)
    with torch.no_grad():
        y = part["y"][rows].flatten(0,1)
        carrier = y-model(x)
    return x,carrier,part["target"][rows].flatten()


def loss(cache,m,batch):
    x,residual,t = batch
    return F.cross_entropy(logits(cache,residual+m(x)),t)


@torch.no_grad()
def score(cache,model=None,batches=None):
    total = 0.
    count = 0
    for x,c,t in batches:
        y = c if model is None else c+model(x)
        total += F.cross_entropy(logits(cache,y),t,reduction="sum").item()
        count += len(t)
    return dict(nll=total/count,ppl=math.exp(total/count),targets=count)


def eval_batches(cache,model):
    return {k:[select(cache,k,model,s) for s in torch.arange(n).split(8)]
            for k,n in COUNTS.items() if k!="train"}


def freeze(cache):
    for k in ("valid","test"):
        part = cache[k]
        sets = [(None,part["y"][s].flatten(0,1),part["target"][s].flatten())
                for s in torch.arange(COUNTS[k]).split(8)]
        yield k,score(cache,batches=sets)

def train_model(cache,seed,mode,lr=LR):
    torch.manual_seed(seed)
    schedule = torch.randperm(COUNTS["train"],generator=torch.Generator().manual_seed(seed))
    train_rows = schedule[:STEPS*BATCH].reshape(STEPS,BATCH)
    calibration_rows = schedule[STEPS*BATCH:STEPS*BATCH+12*BATCH].reshape(12,BATCH)
    started = perf_counter()
    if mode=="dense":
        m = dense(cache)
    else:
        split = ResidualProjection(cache["weight"],cache["bias"],RANK)
        m = split.active.eval()
    train_stream = [select(cache,"train",m,r) for r in train_rows]
    evaluations = eval_batches(cache,m)
    setup_s = perf_counter()-started
    calibration_s = 0.
    if mode in ("axes","drift","periodic"):
        started = perf_counter()
        cal = [select(cache,"train",m,r) for r in calibration_rows]
        m,_ = discover_coordinates(m,lambda m,b:loss(cache,m,b),cal,methods=("axes",))
        calibration_s = perf_counter()-started
    with torch.no_grad():
        x,c,_ = train_stream[0]
        y = cache["train"]["y"][train_rows[0]].flatten(0,1)
        first = float((c+m(x)-y).norm()/y.norm())
        assert first<1e-5
    opt = torch.optim.AdamW(m.parameters(),lr=lr,weight_decay=.01)
    policy = {"svd-drift":"drift","svd-guard":"periodic","svd-scale":"scale"}.get(mode,mode)
    trigger = EvolvingBasis(m,opt,interval=20,window=8,policy=policy) if policy in ("drift","periodic","scale") else None
    if mode=="svd-pairs":
        trigger = PairwiseBasis(m,opt,interval=5)
    if mode=="svd-guard":
        # Last 60 windows are independent of training updates and calibration.
        support = [select(cache,"train",m,r) for r in schedule[-60:].reshape(15,4)]
    timings,losses,events = [],[],[]
    for j,batch in enumerate(train_stream):
        opt.param_groups[0]["lr"] = lr*min(1,(j+1)/5)*(.55+.45*math.cos(math.pi*j/STEPS))
        start = perf_counter()
        opt.zero_grad(set_to_none=True)
        value = loss(cache,m,batch)
        value.backward()
        torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True)
        if trigger:
            trigger.observe()
        opt.step()
        if trigger:
            if mode=="svd-guard":
                k = (j//20)*3
                event = guarded_update(trigger,m,lambda obj,z:loss(cache,obj,z),
                                       support[k:k+2],support[k+2])
            else:
                event = trigger.update()
            if event is not None:
                events.append(event)
        timings.append(perf_counter()-start)
        losses.append(float(value.detach()))
        if (j+1)%25==0:
            print(mode,seed,j+1,round(sum(losses[-25:])/25,4),round(median(timings)*1000,2),flush=True)
    final = {k:score(cache,m,b) for k,b in evaluations.items()}
    if mode=="dense":
        merged = dict(weight=m.weight.detach().clone(),bias=m.bias.detach().clone())
    else:
        split.active = m
        w,b = split.merged()
        merged = dict(weight=w,bias=b)
    with torch.no_grad():
        # Check that folded dense weights produce the same residual stream update.
        x,c,t = evaluations["test"][0]
        old = F.linear(x,cache["weight"],cache["bias"])
        target = c+m(x)
        observed = cache["test"]["y"][:8].flatten(0,1)-old+F.linear(x,**merged)
        error = float((target-observed).norm()/target.norm())
        assert error<1e-5
    row = dict(seed=seed,mode=mode,revision=REV,corpus=SOURCE,steps=STEPS,batch=BATCH,lr=lr,
               rank=RANK if mode!="dense" else None,
               trainable=sum(p.numel() for p in m.parameters()),setup_s=setup_s,calibration_s=calibration_s,
               initial_relative=first,merged_relative=error,
               windows=sha256(train_rows.numpy().tobytes()).hexdigest(),loss=losses,
               events=events,times=timings,train_s=sum(timings),step_ms=1000*median(timings),final=final)
    if mode=="svd-guard" and seed==SEEDS[0] and lr==LR:
        torch.save(merged,ROOT/"merged.pt")
    print(mode,seed,"done",final,flush=True)
    return row

def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",nargs="+",type=int,default=SEEDS)
    cli.add_argument("--modes",nargs="+",choices=MODES)
    cli.add_argument("--skip-frozen",action="store_true")
    cli.add_argument("--rate-check",action="store_true",help="use 3x peak learning rate for controls")
    args = cli.parse_args()
    if args.rate_check:
        if args.modes is None:
            args.modes = ("dense","svd","axes","svd-drift","svd-scale","svd-guard","svd-pairs")
        args.skip_frozen = True
    torch.set_num_threads(1)
    cache = torch.load(ROOT/"cache.pt",map_location="cpu",weights_only=True)
    if not args.skip_frozen:
        base = dict(freeze(cache))
        print("Frozen",base,flush=True)
        Path("results/gpt2-frozen.json").write_text(json.dumps(base,indent=2)+"\n")
    for s in args.seeds:
        for mode in args.modes or MODES:
            prefix = "rate-" if args.rate_check else ""
            row = train_model(cache,s,mode,lr=.0003 if args.rate_check else LR)
            Path(f"results/gpt2-{prefix}{mode}-{s}.json").write_text(json.dumps(row,indent=2)+"\n")


if __name__=="__main__":
    main()
