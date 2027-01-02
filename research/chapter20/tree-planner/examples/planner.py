"""Measure automatic choices and replay on unseen independent CPU inputs."""
import argparse
from collections import Counter
from dataclasses import asdict
import gc
import json
from pathlib import Path
import resource
from statistics import median
import sys
from time import perf_counter

import numpy as np
import torch
from wittalgebra import snapshot
from witthier.sketch import OrderedTree
from wittprobe import fit_products
from witttree import TreeProjection, levels
from wittplan.planner import (profile, operator_candidate, operator_candidates,
                              dense_candidates, product_candidates)


ROOT = Path(__file__).resolve().parents[1]
SEEDS = (35,58,81)


def rand(rows,width,seed):
    return torch.randn(rows,width,generator=torch.Generator().manual_seed(seed))


def prior(n,seed,offset):
    # Repeat the previous symmetric product generator and discover both operands.
    torch.manual_seed(seed+offset)
    groups = n//8
    m = TreeProjection(n,n,groups,{h:1 for h in levels(groups)})
    for e in m.edges.values():
        e.up.normal_(std=len(m.edges)**-.5)
    m.blocks.copy_((m.blocks+m.blocks.mT)*.5)
    for e in m.edges.values():
        e.up.view(-1).copy_(e.down.view(-1))
    labels = np.random.default_rng(seed+1000).permutation(n)
    source = OrderedTree(m.double(),np.argsort(labels))
    fit,report = fit_products(source,n,symmetric=True,tie=True,seed=seed+2000)
    return fit,report.forward


def scenario(kind,n,seed):
    if kind=="product":
        a,pa = prior(n,seed,0)
        b,pb = prior(n,seed,100)
        ref = lambda x:a(b(x))
        size = sum(t.numel()*t.element_size() for m in (a,b) for t in m.state_dict().values())
        options = [operator_candidate("previous",ref,nbytes=size)]
        options.extend(product_candidates(snapshot(a),snapshot(b),ranks=(2,4)))
        return options,ref,[pa,pb]
    if kind=="tree":
        a,pa = prior(n,seed,0)
        return operator_candidates(a,n,torch.float32),a,[pa]
    if kind=="toeplitz":
        idx = torch.arange(n)
        col = torch.exp(-idx.float()/24)
        a = torch.empty(n,n)
        for j in range(0,n,64):
            a[j:j+64] = col[(idx[j:j+64,None]-idx).abs()]
    elif kind=="nearly":
        a = rand(n,24,seed)@rand(24,n,seed+50)/24**.5
        a.add_(rand(n,n,seed+300),alpha=1e-4)
    elif kind=="generic":
        a = rand(n,n,seed)
    else:
        raise ValueError(kind)
    return dense_candidates(a,ranks=(8,32),seed=seed+2000),lambda x:x@a.T,[]


def fresh(catalog,x,y):
    # Retain validation scores from the profile and time each accepted build
    # again on a new batch stream. Use the candidate itself for comparable costs.
    operators = catalog._operators
    test = {}
    split = x.split(catalog.batch)
    for name,op in operators.items():
        result = torch.cat([op(t) for t in split])
        rel = (result.double()-y.double()).norm(dim=1)/y.double().norm(dim=1)
        test[name] = dict(max_error=float(rel.max()),times=[])
    names = list(operators)
    for j in range(9):
        k = -j%len(names)
        batch = split[j%len(split)]
        for name in names[k:]+names[:k]:
            op = operators[name]
            # Group quick calls to keep the timer overhead modest.
            calibrated = next(r for r in catalog.records if r.name==name)
            inner = max(1,min(64,int(.0002/max(calibrated.call_s,1e-9))))
            begin = perf_counter()
            for _ in range(inner):
                op(batch)
            test[name]["times"].append((perf_counter()-begin)/inner)
    for value in test.values():
        value["call_s"] = median(value["times"])
    return test


def request(catalog,test,tag,calls,rtol,cap):
    try:
        decision = catalog.choose(calls=calls,rtol=rtol,max_bytes=cap)
    except ValueError:
        decision = None
    eligible = {r.name:r.setup_s+calls*test[r.name]["call_s"] for r in catalog.records
                if r.reason is None and (cap is None or r.nbytes<=cap)
                and test[r.name]["max_error"]<=rtol}
    oracle = min(eligible,key=eligible.get) if eligible else None
    label = None if decision is None else decision.name
    regret = eligible[label]/eligible[oracle] if label in eligible else None
    return dict(tag=tag,calls=calls,rtol=rtol,cap=cap,pick=label,replay_best=oracle,
                projected_s=decision.total_s if decision else None,ratio=regret,
                search_inclusive_s=(catalog.search_s+calls*test[label]["call_s"] if decision else None))


@torch.no_grad()
def run(kind,n,seed):
    t = perf_counter()
    options,ref,probes = scenario(kind,n,seed)
    acquisition_s = perf_counter()-t
    budgets = [("one",1,1e-5,None),("many",10000,1e-5,None)]
    if kind=="nearly":
        budgets += [("approx",10000,.002,None),("tight",10000,1e-5,n*256)]
    elif kind=="product":
        budgets += [("approx",10000,.045,None),("bounded",10000,.045,n*260)]
    elif kind=="tree":
        budgets += [("bounded",10000,1e-5,n*128)]
    elif kind=="toeplitz":
        budgets += [("bounded",10000,1e-5,n*16)]
    else:
        budgets += [("tight",10000,.01,n*256)]
    runs = []
    for batch in (1,16):
        x = rand(16,n,seed+3000)
        profile_rows = profile(ref,options,x,batch=batch,repeats=9)
        heldout = rand(32,n,seed+4000)
        y = torch.cat([ref(t) for t in heldout.split(batch)])
        test = fresh(profile_rows,heldout,y)
        decisions = [request(profile_rows,test,*b) for b in budgets]
        runs.append(dict(batch=batch,search_s=profile_rows.search_s,
                         records=[asdict(r) for r in profile_rows.records],fresh=test,choices=decisions))
        print(kind,n,seed,batch,[d["pick"] for d in decisions],flush=True)
    return dict(kind=kind,n=n,seed=seed,probes=probes,acquisition_s=acquisition_s,runs=runs)


CASES = [("generic",512),("nearly",2048),("toeplitz",4096),
         ("tree",512),("tree",4096),("product",4096),("product",65536)]


def summarize(data):
    all_choices = []
    for kind,n in CASES:
        for batch in (1,16):
            records = [case for row in data if row["kind"]==kind and row["n"]==n
                       for case in row["runs"] if case["batch"]==batch]
            if not records:
                continue
            selections = {r["tag"]:[] for r in records[0]["choices"]}
            for rec in records:
                for r in rec["choices"]:
                    all_choices.append(r)
                    selections[r["tag"]].append(r["pick"] or "none")
            names = list(records[0]["fresh"])
            print(kind,n,batch,round(1000*median(r["search_s"] for r in records),2),
                  {tag:"/".join(v) for tag,v in selections.items()})
            print("fresh ms",{name:round(1000*median(r["fresh"][name]["call_s"] for r in records),4)
                              for name in names if all(name in r["fresh"] for r in records)})
    valid = [d for d in all_choices if d["ratio"] is not None]
    print("choices",len(all_choices),"feasible",len(valid),"no eligible",
          sum(d["pick"] is None and d["replay_best"] is None for d in all_choices))
    print("exact best",sum(d["pick"]==d["replay_best"] for d in valid),
          "within 10%",sum(d["ratio"]<=1.1 for d in valid),
          "median ratio",median(d["ratio"] for d in valid),
          "worst ratio",max(d["ratio"] for d in valid))
    print(Counter(d["pick"] for d in all_choices))


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--report",action="store_true")
    args = cli.parse_args()
    dest = ROOT/"results/planner.json"
    torch.set_num_threads(1)
    if args.report:
        summarize(json.loads(dest.read_text())["data"])
    else:
        data = []
        for kind,n in CASES:
            for seed in SEEDS:
                gc.collect()
                data.append(run(kind,n,seed))
        peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        result = dict(torch=str(torch.__version__),numpy=np.__version__,threads=torch.get_num_threads(),
                      peak_mib=peak/(2**20 if sys.platform=="darwin" else 1024),data=data)
        dest.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
        summarize(data)
