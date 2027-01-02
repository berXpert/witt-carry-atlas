"""Equal-storage controls for tied reducing subspaces and one-sided QKV."""
import json
from pathlib import Path
from statistics import median
from time import perf_counter

import torch
from wittalgebra import Tree
from wittplan import reduce_family

from wittlearn.invariant import fit_invariants,fit_shared_inputs
from examples.invariant_lm import candidate,capture,names
from examples.model import Corpus,inputs,reload_model


def previous(weights):
    # Exact full-rank four-leaf exports of the same dense source matrices.
    trees = []
    n = 192
    for w in weights:
        leaf = torch.stack([w[k:k+48,k:k+48] for k in range(0,n,48)])
        edges = {}
        for h in (2,4):
            d = n//h
            cross = torch.stack([w[j*d:(j+1)*d,(j^1)*d:((j^1)+1)*d] for j in range(h)])
            u,s,v = torch.linalg.svd(cross)
            left = u*s.sqrt()[:,None,:]
            right = (v.mT*s.sqrt()[:,None,:])[torch.arange(h)^1]
            edges[h] = left,right
        trees.append(Tree(leaf,edges,torch.arange(n)))
    return reduce_family(trees,max_rank=41,max_error=None)


def normerr(y,ref):
    return float((y-ref).norm()/ref.norm())


def measure(fns):
    times = {k:[] for k in fns}
    for f in fns.values():
        f()
    keys = list(fns)
    for j in range(11):
        for k in keys:
            start = perf_counter()
            fns[k]()
            times[k].append(1000*(perf_counter()-start))
        keys = keys[1:]+keys[:1]
    return {k:median(v) for k,v in times.items()}


def systems(seed):
    gen = torch.Generator().manual_seed(seed)
    q = torch.linalg.qr(torch.randn(192,192,dtype=torch.double,generator=gen))[0]
    groups = torch.randn(12,4,48,48,dtype=torch.double,generator=gen)/48**.5
    a = torch.stack([q@torch.block_diag(*d)@q.T for d in groups])
    noise = torch.randn(a.shape,generator=gen,dtype=torch.double)/192**.5
    for eps in (0.,.001,.03,.1,.25):
        yield str(eps),(a+eps*noise).float()
    yield "random",noise.float()


@torch.no_grad()
def trial(w,seed):
    n = w.size(-1)
    x = torch.randn(64,n,generator=torch.Generator().manual_seed(seed+6000))
    def chain(x,fn):
        for i in range(7,-1,-1):
            x = fn(x,i)
        return x

    started = perf_counter()
    model,e = fit_invariants(w,4,filter_steps=160,iterations=56,seed=seed,max_error=None)
    setup = perf_counter()-started
    initial,_ = fit_invariants(w,4,filter_steps=160,iterations=0,seed=seed,max_error=None)
    identity,_ = fit_invariants(w,4,filter_steps=0,iterations=0,max_error=None)
    pre = previous(w)
    low = [fit_shared_inputs([a],32) for a in w]
    saved = model.chain(range(8))
    assert model.nbytes==sum(t.nbytes for t in low)==4*n*n*4
    assert pre.nbytes<=model.nbytes
    dense = torch.linalg.multi_dot(tuple(w[:8]))
    ref = chain(x.double(),lambda z,i:z@w[i].double().T)
    base = dict(weight=normerr(model.dense(),w),
                worst=max(e),initial=normerr(initial.dense(),w),identity=normerr(identity.dense(),w),
                svd=normerr(torch.cat([a.dense() for a in low]),w),
                previous=normerr(torch.stack([op(torch.eye(n)).T for op in pre.operators]),w),
                setup_s=setup,previous_bytes=pre.nbytes,bytes=model.nbytes)
    fns = dict(dense=lambda:chain(x,lambda z,i:z@w[i].T),
               dense_compiled=lambda:x@dense.T,compiled=lambda:saved(x,0),
               previous=lambda:chain(x,lambda z,i:pre.operators[i](z)),
               svd=lambda:chain(x,lambda z,i:low[i](z,0)))
    base["chain"] = {k:normerr(fn().double(),ref) for k,fn in fns.items()}
    base["ms"] = measure(fns)
    assert normerr(saved(x,0),chain(x,model))<1e-5
    return base

@torch.no_grad()
def inference(teacher,w,seed):
    c = Corpus()
    gen = torch.Generator().manual_seed(seed+4000)
    data = [inputs(*c.batch(16,gen)[:2]) for _ in range(16)]
    probe = inputs(*c.batch(32,gen)[:2])
    models = {mode:candidate(mode,teacher,w,data,probe,seed)[0] for mode in
              ("dense","invariant","previous","independent-act","shared-act")}
    calibration = capture(teacher,data)
    checks = capture(teacher,[probe])
    rhs = []
    for j,(a,b) in enumerate(zip(calibration,checks)):
        weights = w[3*j:3*j+3]
        packed = weights.flatten(0,1).contiguous()
        shared = fit_shared_inputs(weights,48,inputs=a)
        independent = [fit_shared_inputs([m],32,inputs=a) for m in weights]
        for batch in (1,16):
            x = b[:batch*63]
            fns = dict(dense=lambda:torch.stack([x@m.T for m in weights],1),
                       dense_packed=lambda:(x@packed.T).reshape(len(x),3,192),
                       shared=lambda:shared(x),
                       independent=lambda:torch.stack([op(x,0) for op in independent],1))
            target = fns["dense"]()
            rhs.append(dict(layer=j,batch=batch,ms=measure(fns),
                            errors={k:normerr(fn(),target) for k,fn in fns.items()}))
    full = {}
    for batch in (1,16):
        x = probe[:batch]
        full[batch] = measure({name:(lambda model=model:model(x)) for name,model in models.items()})
    return dict(banks=rhs,full=full)


if __name__=="__main__":
    torch.set_num_threads(1)
    for seed in (35,58,81):
        teacher,_ = reload_model(f"dist/scale-900-{seed}.pt")
        weights = torch.stack([teacher.get_submodule(p).weight.detach() for p in names()])
        results = {}
        for name,w in [*systems(seed),("learned",weights)]:
            row = trial(w,seed)
            print(seed,name,row["weight"],row["chain"]["compiled"],flush=True)
            results[name] = row
        info = dict(seed=seed,controls=results,timing=inference(teacher,weights,seed))
        Path(f"results/invariant-{seed}.json").write_text(json.dumps(info,indent=2)+"\n")
