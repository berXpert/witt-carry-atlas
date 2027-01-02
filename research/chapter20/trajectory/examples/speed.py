"""Compare previous fixed, new frames, and deployed projections on a single CPU."""
import json
from pathlib import Path
from statistics import median
from time import perf_counter

import torch
from torch.nn import functional as F
from examples import large as lm
from examples.model import reload_model
from examples.trajectory import search
from wittalgebra.observe import IOProjection
from wittpath.frames import frame_model,install_,rounded,materialize
from wittpath.packing import pack4


@torch.no_grad()
def packing(model,x):
    data = []
    def sample(m,inputs):
        z = F.linear(inputs[0],m.down)
        q = pack4(z)
        assert torch.equal(q.unpack(),rounded(z,4))
        data.append((z.numel()*z.element_size(),q.nbytes))
    hooks = [m.register_forward_pre_hook(sample) for m in model.modules() if isinstance(m,IOProjection)]
    try:
        model(x)
    finally:
        for h in hooks:
            h.remove()
    assert len(data)==36
    return dict(raw=sum(a for a,b in data),packed=sum(b for a,b in data),layers=len(data))


def run(s,c):
    ref = reload_model(f"dist/large-student-{s}.pt")[0]
    dense = reload_model(f"dist/large-prefix-{s}.pt")[0]
    m = frame_model(ref)
    gen = torch.Generator().manual_seed(s+30000)
    cal = [c.batch(lm.BATCH,gen) for _ in range(4)]
    tmp = torch.optim.AdamW(m.parameters(),lr=lm.LR,weight_decay=.01)
    values,_,info = search(m.train(),tmp,cal,lm.CUT,True)
    install_(m,values)
    exported = materialize(m.eval())
    models = {"dense":dense,"fixed":ref,"framed":m}
    times = {k:dict(forward=[],update=[]) for k in [*models,"exported","block50"]}
    block = reload_model(f"dist/budget-50-{s}.pt")[0]
    x = cal[0][0]
    tensors = packing(exported,x)
    with torch.no_grad():
        assert torch.equal(ref(x),exported(x)) and torch.equal(m(x),exported(x))
        extra = dict(models,exported=exported,block50=block)
        for j in range(15):
            order = list(extra)
            for k in order[j%5:]+order[:j%5]:
                t = perf_counter()
                extra[k](x)
                elapsed = (perf_counter()-t)*1000
                if j>=3:
                    times[k]["forward"].append(elapsed)
    # Block50 is a final compact checkpoint. Measure its shape at a fresh restart.
    models["block50"] = block
    opts = {k:torch.optim.AdamW(m.train().parameters(),lr=lm.LR,weight_decay=.01) for k,m in models.items()}
    g = torch.Generator().manual_seed(s+1000)
    for _ in range(lm.CUT):
        c.batch(lm.BATCH,g)
    for j in range(24):
        batch = c.batch(lm.BATCH,g)
        order = list(models)
        for k in order[j%4:]+order[:j%4]:
            t = perf_counter()
            lm.update(models[k],opts[k],batch,lm.CUT+j,None)
            times[k]["update"].append((perf_counter()-t)*1000)
    assert all(torch.equal(p,q) for p,q in zip(ref.parameters(),m.parameters()))
    print(s,tensors,info["time_s"],{k:round(median(row["update"]),2) for k,row in times.items() if row["update"]})
    lm.write(dict(seed=s,history=tensors,fit_s=info["time_s"],samples=times),f"results/speed-{s}.json")


if __name__=="__main__":
    torch.set_num_threads(1)
    c = lm.corpus()
    for seed in (35,58,81):
        run(seed,c)
