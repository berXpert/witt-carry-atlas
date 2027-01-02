"""CPU nanochat paired restarts with online factor-coordinate changes."""
import argparse
from hashlib import sha256
import json
import math
from pathlib import Path
from statistics import mean
from time import perf_counter

import torch
from torch.nn import functional as F
from wittrank import Corpus
from wittlearn import discover_coordinates
from wittmove.transport import EvolvingBasis
from wittmove.pairs import PairwiseBasis
from examples.model import inputs,logits,evaluate,reload_model,save_model,REVISION


def loss(m,batch):
    x,y,t = batch
    return F.cross_entropy(logits(m,inputs(x,y)).flatten(0,1),t.flatten())


def train(m,c,seed,steps,lr,options,probe,*,start=0):
    m.train()
    opt = torch.optim.AdamW(m.parameters(),lr=lr,weight_decay=.01)
    factory = PairwiseBasis if "angle" in options else EvolvingBasis
    control = factory(m,opt,**options) if options else None
    events = []
    observe = 0.
    gen = torch.Generator().manual_seed(seed)
    digest = sha256()
    trace = []
    begin = perf_counter()
    for step in range(steps):
        x,y,t = c.batch(16,gen)
        digest.update(torch.cat((x,t),dim=1).byte().numpy().tobytes())
        if step<start:
            continue
        opt.param_groups[0]["lr"] = lr*min((step+1)/40,1)*(.55+.45*math.cos(math.pi*step/steps))
        opt.zero_grad(set_to_none=True)
        z = logits(m,inputs(x,y))
        loss = F.cross_entropy(z.flatten(0,1),t.flatten())
        loss.backward()
        torch.nn.utils.clip_grad_norm_(m.parameters(),1.)
        active = control is not None and step+1<steps
        if active:
            t0 = perf_counter()
            control.observe()
            observe += perf_counter()-t0
        opt.step()
        if active:
            boundary = (control.n+1)%control.interval==0
            if boundary:
                with torch.no_grad():
                    before = m(probe)
            event = control.update()
            if event is not None:
                with torch.no_grad():
                    err = float((m(probe)-before).norm()/before.norm())
                assert err<1e-5
                event.update(relative=err,actual_step=step+1)
                events.append(event)
                print("event",step+1,len(event["changed"]),round(mean(event["gain"].values()),5),err,flush=True)
        if (step+1)%100==0:
            assert torch.isfinite(loss)
            trace.append(float(loss.detach()))
    m.eval()
    return dict(seconds=perf_counter()-begin,trace=trace,windows=digest.hexdigest(),events=events,observe_s=observe)


MODES = {
    "fixed":{},
    "pairs":dict(angle=.08),
    "ema":dict(angle=0.,scale=1.04),
    "joint":dict(angle=.08,scale=1.04),
    "drift":dict(policy="drift"),
    "periodic":dict(policy="periodic"),
    "diagonal":dict(policy="periodic",state="diagonal"),
    "reset":dict(policy="periodic",state="reset"),
    "scale":dict(policy="scale"),
    "frequent":dict(policy="drift",interval=25),
}


def run(seed,mode):
    c = Corpus()
    path = Path(f"dist/initial-300-50-{seed}.pt")
    source,abc = reload_model(path)
    assert c.alphabet==abc
    ranks = torch.load(path,weights_only=True)["ranks"]
    gen = torch.Generator().manual_seed(seed+12000)
    cal = [c.batch(16,gen) for _ in range(12)]
    m,info = discover_coordinates(source,loss,cal,methods=("axes",))
    probe = inputs(*c.batch(4,torch.Generator().manual_seed(seed+24000))[:2])
    opts = MODES[mode]
    print(seed,mode,flush=True)
    first = train(m,c,seed+1000,900,.003,opts,probe,start=300)
    second = train(m,c,seed+8000,300,.001,opts,probe)
    metrics = evaluate(m,c)
    name = f"move-{mode}-{seed}"
    save_model(m,abc,f"dist/{name}.pt",ranks)
    row = dict(seed=seed,mode=mode,options=opts,revision=REVISION,corpus=c.sha256,
               initial_sha256=sha256(path.read_bytes()).hexdigest(),ranks=ranks,
               fit_s=info.calibration_s+info.search_s,middle_train=first,train=second,final=metrics)
    Path(f"results/{name}.json").write_text(json.dumps(row,indent=2)+"\n")
    print(name,metrics,flush=True)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",nargs="+",type=int,default=[35,58,81])
    cli.add_argument("--modes",nargs="+",choices=MODES,default=["drift"])
    args = cli.parse_args()
    torch.set_num_threads(1)
    for mode in args.modes:
        for seed in args.seeds:
            run(seed,mode)
