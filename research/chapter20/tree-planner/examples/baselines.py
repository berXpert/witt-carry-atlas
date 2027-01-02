"""Precompute dense chains and move known permutations outside the loop."""
import json
from pathlib import Path
from time import perf_counter
import torch
from threadpoolctl import threadpool_limits

from examples.chain import bench, Diffusion, repeat, relative
from examples.shuffled import fp32, scramble
from wittplan import discover_uniform, compile_chain


@torch.no_grad()
def trial(n,seed):
    rng = torch.Generator().manual_seed(seed+4000)
    ids = torch.randperm(n,generator=rng)
    inv = ids.argsort()
    sources = [Diffusion(n,s) for s in (seed,seed+100)]
    fits = [discover_uniform(scramble(a,ids,inv),n,seed=seed+5000+j*100)[0]
            for j,a in enumerate(sources)]
    op = compile_chain(fits,repeat=4,max_rank=1)
    data = torch.randn(5,n,generator=rng)
    ref = repeat(*sources,data.double().index_select(1,ids)).index_select(1,inv)
    direct = [fp32(a) for a in sources]
    fast = scramble(lambda x:repeat(*direct,x),ids,inv)
    times,build,errors = {},{},{}
    def check(name,fn):
        y = torch.stack([fn(x) for x in data])
        errors[name] = max(relative(v,target) for v,target in zip(y,ref))
        if not name.endswith("-compiled"):
            assert errors[name]<1e-5
        v = data[-1]
        times[name] = bench(lambda:fn(v),11)
    check("hoisted",fast)
    check("shared",op)
    if n<=4096:
        eye = torch.eye(n)
        a,b = [scramble(src,ids,inv)(eye).T.contiguous() for src in direct]
        del eye
        for label,A,B in (("torch",a,b),("numpy",a.numpy(),b.numpy())):
            t = perf_counter()
            p = A@B
            q = p@p
            c = q@q
            build[label] = perf_counter()-t
            del p,q
            def whole(x):
                return repeat(lambda z:A@z,lambda z:B@z,x)
            if label=="torch":
                check(label+"-compiled",lambda x:c@x)
                check(label+"-chain",whole)
            else:
                check(label+"-compiled",lambda x:torch.from_numpy(c@x.numpy()))
                check(label+"-chain",lambda x:torch.from_numpy(whole(x.numpy())))
                v = data[-1].numpy()
                times[label+"-compiled"] = bench(lambda:c@v,11)
                times[label+"-chain"] = bench(lambda:whole(v),11)
            del c
            # Repeat the setup in float64, then store the result as float32.
            t = perf_counter()
            left,right = ((A.double(),B.double()) if label=="torch"
                          else (A.astype("float64"),B.astype("float64")))
            p = left@right
            q = p@p
            c = (q@q).float() if label=="torch" else (q@q).astype("float32")
            build[label+"-hi"] = perf_counter()-t
            if label=="torch":
                check(label+"-hi",lambda x:c@x)
            else:
                check(label+"-hi",lambda x:torch.from_numpy(c@x.numpy()))
                times[label+"-hi"] = bench(lambda:c@v,11)
            del c,p,q,left,right
    print(n,seed,times,flush=True)
    return dict(n=n,seed=seed,ms=times,dense_build_s=build,worst=errors)


if __name__=="__main__":
    torch.set_num_threads(1)
    with threadpool_limits(limits=1):
        rows = [trial(n,s) for n in (256,1024,4096,65536,1048576) for s in (35,58,81)]
        Path("results/baselines.json").write_text(json.dumps(rows,indent=2)+"\n")
