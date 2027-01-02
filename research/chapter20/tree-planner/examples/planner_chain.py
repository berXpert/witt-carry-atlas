"""Do the empirical choices recognize a family that supports shared reduction?"""
from dataclasses import asdict
import json
from pathlib import Path

import torch
from examples.chain import Diffusion,acquire,repeat
from examples.planner import fresh,prior,rand,request,SEEDS
from wittplan.planner import profile,sequence_candidates


@torch.no_grad()
def run(kind,n,seed):
    if kind=="diffusion":
        a,_ = acquire(Diffusion(n,seed),n,seed)
        b,_ = acquire(Diffusion(n,seed+100),n,seed+100)
    elif kind=="generic":
        a,_ = prior(n,seed,0)
        b,_ = prior(n,seed,100)
    ref = lambda x:repeat(a,b,x,4)
    catalog = profile(ref,sequence_candidates([a,b],power=4),rand(12,n,seed+5000),repeats=9)
    x = rand(24,n,seed+6000)
    test = fresh(catalog,x,ref(x))
    requests = [request(catalog,test,tag,calls,1e-5,None)
                for tag,calls in (("one",1),("many",10000))]
    assert all(q["ratio"] is not None for q in requests)
    print(n,seed,kind,catalog.frontier(),{k:v["call_s"]*1000 for k,v in test.items()},flush=True)
    return dict(kind=kind,n=n,seed=seed,records=[asdict(r) for r in catalog.records],
                search_s=catalog.search_s,fresh=test,choices=requests,frontier=catalog.frontier())


if __name__=="__main__":
    torch.set_num_threads(1)
    data = [run(kind,n,seed) for kind,n in (("generic",4096),("diffusion",4096),("diffusion",65536))
            for seed in SEEDS]
    Path("results/planner-chain.json").write_text(json.dumps(data,indent=2)+"\n")
