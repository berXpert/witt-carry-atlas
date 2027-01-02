"""Learn scrambled coordinates using forward calls only, then reuse a compiled chain."""
import argparse
from pathlib import Path
import torch

from wittplan import discover_uniform, reduce_family, Reduced, profile_chain
from examples.chain import Diffusion, repeat, relative
from examples.shuffled import scramble


@torch.no_grad()
def main(n,save,plan):
    torch.set_num_threads(1)
    gen = torch.Generator().manual_seed(4035)
    ids = torch.randperm(n,generator=gen)
    inv = ids.argsort()
    actions = [scramble(Diffusion(n,s),ids,inv) for s in (35,135)]
    fits = [discover_uniform(f,n,seed=5035+j) for j,f in enumerate(actions)]
    sources = [op for op,report in fits]
    print("Width",n,"forward vectors per input",[report.probes for _,report in fits])
    reduced = reduce_family(sources,max_rank=2)
    print("Retained directions per level",reduced.level_ranks)
    a,b = reduced.operators
    op = (a@b).power(4)
    if save:
        torch.save(op.state_dict(),save)
        op = Reduced.from_state_dict(torch.load(save,map_location="cpu",weights_only=True))
    print("Deployed MiB",round(op.nbytes/2**20,4))
    x = torch.randn(2,n,generator=gen)
    ref = repeat(*actions,x.double())
    err = relative(op(x),ref)
    residual = relative(actions[0](a.inverse()(x).double()),x)
    print("Eight-step error",err,"solve residual",residual)
    assert max(err,residual)<1e-5
    if plan:
        probes = torch.randn(4,n,generator=gen)
        cat = profile_chain(sources,probes,repeat=4,ranks=(2,))
        print("Full profile seconds",round(cat.search_s,5),"projected switches",cat.frontier())
        for calls in (1,10000):
            winner = cat.choose(calls=calls)
            print(calls,"calls",winner.name,round(winner.call_s*1000,4),"ms per vector")
            assert relative(winner(x),ref)<1e-5


if __name__=="__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--width",type=int,default=4096)
    parser.add_argument("--save",type=Path)
    parser.add_argument("--plan",action="store_true")
    args = parser.parse_args()
    main(args.width,args.save,args.plan)
