"""Larger, longer upstream nanochat over WikiText-2 with interleaved paired steps."""
from dataclasses import asdict
import math
from time import perf_counter

import torch
from examples import large as lm
from examples.long_prefix import BATCH,DEPTH
from wittpath.budget import fit_blocks
from wittlearn import discover_coordinates


def compact(model,c,s):
    groups = {k:k.split(".")[2] for k,m in model.named_modules()
              if k.startswith("transformer.h.") and k.endswith((".c_q",".c_k",".c_v",".c_fc",".c_proj"))}
    assert len(groups)==6*DEPTH
    g = torch.Generator().manual_seed(s+4000)
    data = [c.batch(BATCH,g)[0] for _ in range(16)]
    probe = c.batch(2*BATCH,g)[0]
    start = perf_counter()
    fit = fit_blocks(model,groups,data,probe,seed=s+5000,rank_step=16,probes=4,
                     select=lambda z:z[:,-lm.SPAN:])
    ceiling = sum(model.get_submodule(k).weight.numel() for k in groups)//2
    global_plan = fit.plan(ceiling)
    spend = global_plan.parameters
    minimum = math.ceil(spend/(2*DEPTH))
    plan = fit.plan(spend,minimum=dict.fromkeys(groups.values(),minimum),exact=True)
    initial = fit.compact(plan)
    fit_s = perf_counter()-start
    print(s,"floor",minimum,plan.per_block,round(fit_s,2),flush=True)
    del fit
    g = torch.Generator().manual_seed(s+12000)
    batches = [c.batch(BATCH,g) for _ in range(12)]
    start = perf_counter()
    student,info = discover_coordinates(initial,lm.loss,batches,methods=("axes",))
    axes_s = perf_counter()-start
    sample = c.batch(BATCH,torch.Generator().manual_seed(s+15000))[0]
    with torch.no_grad():
        z = model(sample)
        y = initial(sample)
        pred = student(sample)
        shifted = float((pred-y).norm()/y.norm())
        teacher = float((pred-z).norm()/z.norm())
        assert shifted<1e-5
    stats = dict(minimum=minimum,ceiling=ceiling,global_plan=asdict(global_plan),plan=asdict(plan),
                 fit_s=fit_s,axes_s=axes_s,axes_shift=shifted,teacher_shift=teacher,axes=asdict(info))
    return student,stats
