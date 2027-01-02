"""Matched six-seed experiment on setting minimum capacity by Transformer block."""
import argparse
from dataclasses import asdict
from hashlib import sha256
import json
from pathlib import Path
from time import perf_counter

import torch
from wittalgebra.observe import allocate_ranks
from wittlearn import discover_coordinates
from wittpath.budget import fit_blocks
from examples.large import BATCH,CUT,TOTAL,SPAN,corpus,loss,train,evaluate,write
from examples.model import reload_model,save_model,REVISION


def study(c,seed,floors,projection):
    base = json.loads(Path("results/budget-controls.json").read_text())["rows"][str(seed)]
    src = Path(f"dist/large-prefix-{seed}.pt")
    teacher,identifier = reload_model(src)
    assert identifier==c.metadata["tokenizer"]==base["tokenizer"]
    assert c.metadata["sha256"]==base["corpus"] and REVISION==base["revision"]
    digest = sha256(src.read_bytes()).hexdigest()
    assert digest==base["initial_sha256"]
    groups = {name:name.split(".")[2] for name,m in teacher.named_modules()
              if name.startswith("transformer.h.")
              and name.endswith((".c_q",".c_k",".c_v",".c_fc",".c_proj"))}
    assert len(groups)==36 and len(set(groups.values()))==6
    gen = torch.Generator().manual_seed(seed+4000)
    data = [c.batch(BATCH,gen)[0] for _ in range(16)]
    probe = c.batch(2*BATCH,gen)[0]
    budget = sum(teacher.get_submodule(k).weight.numel() for k in groups)//2
    assert budget==base["budget"]
    t = perf_counter()
    fit = fit_blocks(teacher,groups,data,probe,seed=seed+5000,rank_step=16,
                     probes=4,select=lambda y:y[:,-SPAN:])
    fit_s = perf_counter()-t
    # Reconstruct the previous unconstrained ranks from exactly the same fit.
    prev = allocate_ranks(fit.paths,budget,losses={k:fit.losses[k[0]] for k in fit.paths})
    assert {k[0]:v for k,v in prev.items()}==base["ranks"]
    spend = base["selected"]
    plan = fit.plan(budget)
    assert plan.parameters==spend and plan.ranks==base["ranks"]
    table = dict(seed=seed,units=fit.units,biases=fit.biases,groups=groups,
                 losses=fit.losses,global_plan=asdict(plan),fit_s=fit_s,
                 initial_sha256=digest,corpus=c.metadata["sha256"],tokenizer=identifier,
                 revision=REVISION)
    profile_path = Path(f"results/budget-profile-{seed}.json")
    if not profile_path.exists() or not projection:
        write(table,profile_path)
    else:
        old = json.loads(profile_path.read_text())
        assert all(old[k]==v for k,v in json.loads(json.dumps(table)).items() if k!="fit_s")
    # Round down 25% of each original dense layer size to whole rank steps.
    lower = {k:16*(teacher.get_submodule(k).weight.numel()//(64*fit.units[k]))
             for k in groups} if projection else {}
    print(seed,"fit",fit_s,plan.per_block,flush=True)
    for pct in floors:
        minimum = (spend*pct+599)//600
        t = perf_counter()
        plan = fit.plan(spend,minimum=dict.fromkeys(groups.values(),minimum),minimum_rank=lower,exact=True)
        initial = fit.compact(plan)
        plan_s = perf_counter()-t
        print(seed,pct,"plan",plan_s,plan.per_block,flush=True)
        gen = torch.Generator().manual_seed(seed+12000)
        gradients = [c.batch(BATCH,gen) for _ in range(12)]
        student,coord = discover_coordinates(initial,loss,gradients,methods=("axes",))
        sample = c.batch(BATCH,torch.Generator().manual_seed(seed+15000))[0]
        with torch.no_grad():
            before = initial(sample)
            after = student(sample)
            original = teacher(sample)
            rel = float((after-before).norm()/before.norm())
            teacher_rel = float((original-after).norm()/original.norm())
            assert rel<1e-5
        first = evaluate(student,c)
        assert first["params"]==base["fixed"]["params"]
        training = train(student,c,seed,CUT,TOTAL)
        assert training["windows"]==base["windows"]
        final = evaluate(student,c)
        name = f"budget-projection-{pct}-{seed}" if projection else f"budget-{pct}-{seed}"
        dest = f"dist/{name}.pt"
        save_model(student,identifier,dest,plan.ranks)
        check,tokenizer = reload_model(dest)
        assert tokenizer==identifier
        with torch.no_grad():
            torch.testing.assert_close(check(sample),student(sample),atol=0,rtol=0)
        row = dict(seed=seed,pct=pct,minimum=minimum,plan=asdict(plan),plan_s=plan_s,
                   initial=first,final=final,train=training,axes_relative=rel,
                   teacher_relative=teacher_rel,coord=asdict(coord),prefix_sha256=digest)
        if projection:
            row.update(minimum_rank=lower,refit_s=fit_s)
        write(row,f"results/{name}.json")
        print(seed,pct,"final",final,flush=True)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",type=int,nargs="+",default=[35,58,81,104,127,150])
    cli.add_argument("--floors",type=int,nargs="+",choices=range(101),default=[50,90])
    cli.add_argument("--projection",action="store_true",help="also impose per-projection rank floors")
    args = cli.parse_args()
    torch.set_num_threads(1)
    windows = corpus()
    for seed in args.seeds:
        study(windows,seed,args.floors,args.projection)
