"""Paired language modeling benchmark. Run as a module from this directory."""
import argparse
import json
import math
from pathlib import Path
import time

import torch
from torch.nn import functional as F

from wittrank import Config,LanguageModel,calibrate
from wittrank.compress import target_ranks
from wittrank.corpus import Corpus


STEPS = 1200
BATCH = 16
LEARNING_RATE = .003
VARIANTS = ("dense","dense64","dense52","attention","block4","block2","r4","r8",
            "r16","adaptive8","adaptive0","identity8","budget8","joint8","jointFixed","wideblocks")


def configuration(name,layout):
    if name.startswith("dense"):
        return Config(width=int(name[5:] or 96))
    if name=="attention":
        return Config(groups=(4,1,4,4,1))
    if name.startswith("block"):
        return Config(groups=(int(name[-1]),)*5)
    if name in ("budget8","joint8","jointFixed","wideblocks"):
        # One module costs 6*d per rank, for both attention and FFN.
        # Give the top two validation-sensitive modules 20 each, rather
        # than allocating 8 to all five. Both choices spend 40 ranks.
        order = sorted(range(5),key=lambda i: -layout["penalties"][i]["4"])
        if name == "wideblocks":
            # 1/2 + 1/2 + 1/2 + 1/4 + 1/8 spends the 96-wide rank-8 budget.
            return Config(groups=tuple((2,2,2,4,8)[order.index(i)] for i in range(5)))
        ranks = target_ranks([{4:s["4"]} for s in layout["penalties"]],40)
        groups = (4,)*5 if name=="budget8" else tuple(layout["groups"])
        return Config(groups=groups,rank=ranks,rotation=1 if name=="jointFixed" else 4)
    if name.startswith("adaptive"):
        return Config(groups=tuple(layout),rank=int(name[-1]))
    if name=="identity8":
        return Config(groups=(4,)*5,rank=8,rotation=1)
    if name in VARIANTS and name.startswith("r"):
        return Config(groups=(4,)*5,rank=int(name[1:]))
    raise ValueError(name)


def schedule(step,steps):
    warmup = min(50,steps//4)
    if step <= warmup:
        return LEARNING_RATE*step/warmup
    return LEARNING_RATE*(.55+.45*math.cos(math.pi*(step-warmup)/(steps-warmup)))


@torch.no_grad()
def evaluate(m,c,split,limit=None):
    m.prepare()
    total = correct = n = 0
    for i,(src,prefix,target) in enumerate(c.batches(split)):
        if limit is not None and i>=limit:
            break
        logits = m(src,prefix)
        total += F.cross_entropy(logits.flatten(0,1),target.flatten(),reduction="sum").item()
        correct += (logits.argmax(-1)==target).sum().item()
        n += target.numel()
    return dict(n=n,nll=total/n,bpc=total/n/math.log(2),ppl=math.exp(total/n),acc=correct/n)


def fit(c,config,seed,steps):
    torch.manual_seed(seed)
    generator = torch.Generator().manual_seed(1000+seed)
    m = LanguageModel(config)
    optimizer = torch.optim.AdamW(m.parameters(),lr=LEARNING_RATE,weight_decay=.01)
    trace = []
    start = time.perf_counter()
    for j in range(1,steps+1):
        src,prefix,target = c.batch(BATCH,generator)
        optimizer.param_groups[0]["lr"] = schedule(j,steps)
        optimizer.zero_grad(set_to_none=True)
        logits = m(src,prefix)
        loss = F.cross_entropy(logits.flatten(0,1),target.flatten())
        loss.backward()
        torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True)
        optimizer.step()
        if j%100==0:
            trace.append(round(loss.item(),6))
    return m.prepare(),time.perf_counter()-start,trace


def run(seed,names,steps,result_dir,weights):
    c = Corpus()
    result_dir.mkdir(exist_ok=True,parents=True)
    weights.mkdir(exist_ok=True,parents=True)
    calibration = result_dir/f"allocation-{seed}.json"
    for name in names:
        layout = None
        if name.startswith("adaptive") or name in ("budget8","joint8","jointFixed","wideblocks"):
            layout = json.loads(calibration.read_text())
            if name.startswith("adaptive"):
                layout = layout["groups"]
        config = configuration(name,layout)
        m,elapsed,trace = fit(c,config,seed,steps)
        if name=="dense":
            start = time.perf_counter()
            info = calibrate(m,c)
            score = dict(reference_nll=info.reference_nll,penalties=info.penalties,groups=info.groups)
            score["seconds"] = time.perf_counter()-start
            calibration.write_text(json.dumps(score,indent=2)+"\n")
            print("allocation",seed,score["groups"],flush=True)
        p = sum(w.numel() for w in m.parameters())
        valid = evaluate(m,c,"valid")
        test = evaluate(m,c,"test")
        out = dict(name=name,seed=seed,steps=steps,batch=BATCH,config=vars(config),
                   params=p,seconds=elapsed,train_trace=trace,valid=valid,test=test,
                   torch=str(torch.__version__),sha256=c.sha256)
        m.save(weights/f"{name}-{seed}.pt",c.alphabet)
        (result_dir/f"{name}-{seed}.json").write_text(json.dumps(out,indent=2)+"\n")
        print(seed,name,p,round(elapsed,2),round(valid["ppl"],4),
              round(test["ppl"],4),round(test["acc"],4),flush=True)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seed",type=int,default=35)
    cli.add_argument("--names",nargs="+",choices=VARIANTS,default=VARIANTS)
    cli.add_argument("--steps",type=int,default=STEPS)
    cli.add_argument("--results",type=Path,default=Path("results"))
    cli.add_argument("--weights",type=Path,default=Path("dist"))
    args = cli.parse_args()
    if args.steps<1:
        cli.error("positive steps required")
    torch.set_num_threads(1)
    run(args.seed,args.names,args.steps,args.results,args.weights)
