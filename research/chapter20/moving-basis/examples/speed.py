"""Warm sequential CPU timing. No evaluation probes in the training loop."""
import json
from pathlib import Path
from statistics import median,mean
from time import perf_counter

import torch
from wittrank import Corpus
from wittlearn import discover_coordinates
from wittmove import EvolvingBasis,PairwiseBasis
from examples.model import reload_model,inputs
from examples.moving import loss,MODES


def measure(mode,cal,batches):
    path = {"dense":"scale-300-35","release":"rank-release-24-35"}.get(mode,"initial-300-50-35")
    m,_ = reload_model(Path(f"dist/{path}.pt"))
    if mode not in ("dense","release"):
        m,_ = discover_coordinates(m,loss,cal,methods=("axes",))
    z = inputs(*batches[0][:2])
    forward = []
    with torch.no_grad():
        for j in range(25):
            t = perf_counter()
            m(z)
            if j>=5:
                forward.append(1000*(perf_counter()-t))
    if mode=="release":
        return dict(forward=forward)
    m.train()
    opt = torch.optim.AdamW(m.parameters(),lr=.001)
    def update(batch,control):
        opt.zero_grad(set_to_none=True)
        loss(m,batch).backward()
        torch.nn.utils.clip_grad_norm_(m.parameters(),1.)
        if control:
            control.observe()
        opt.step()
        if control:
            control.update()
    for batch in batches[:5]:
        update(batch,None)
    opt = torch.optim.AdamW(m.parameters(),lr=.001)
    factory = EvolvingBasis if mode=="drift" else PairwiseBasis
    control = factory(m,opt,**MODES[mode]) if mode not in ("dense","fixed") else None
    samples = []
    for batch in batches[5:]:
        t = perf_counter()
        update(batch,control)
        samples.append(1000*(perf_counter()-t))
    return dict(forward=forward,step=samples)


def main():
    torch.set_num_threads(1)
    c = Corpus()
    def draw(seed,n):
        gen = torch.Generator().manual_seed(seed)
        return [c.batch(16,gen) for _ in range(n)]
    cal,batches = draw(12035,12),draw(1035,105)
    order = ("dense","fixed","ema","pairs","drift","release")
    all_runs = {k:[] for k in order}
    for mode in order+order[::-1]:
        r = measure(mode,cal,batches)
        all_runs[mode].append(r)
        print(mode,median(r["forward"]),mean(r.get("step",[0])),flush=True)
    Path("results/timing.json").write_text(json.dumps(all_runs,indent=2)+"\n")


if __name__=="__main__":
    main()
