"""Untimed extended checks. Run after generating checkpoints and timings."""
from argparse import ArgumentParser
from pathlib import Path

import numpy as np

from examples import benchmark
from examples.cycles import hidden
from wittcommon import local, orthogonal, cycles


def verify_chains():
    for method in (local,orthogonal):
        for n,g in benchmark.GROUPS.items():
            kind = method.__name__.split(".")[-1]
            mats = benchmark.generate(kind,n,g)
            plan = method.discover(mats)
            rng = np.random.default_rng(58+n)
            rng.standard_normal(n)
            rng.standard_normal((n,32))
            queries = benchmark.queries(rng,n)[1:]
            assert len(set(order for order,_ in queries)) == 448
            worst = 0.
            for order,x in queries:
                ref = benchmark.numpy_chain(mats,order,x)
                y = plan.product(order,x)
                worst = max(worst,benchmark.check(y,ref))
            print(kind,n,len(queries),"chains, worst relative error",worst)


def verify_cycles():
    import wittbasis
    counts = np.zeros(4,dtype=int)
    for n in (31,47,81,127,243,257,509):
        for seed in range(8):
            for sign in (-1,1):
                a,b,c = hidden(n,seed,sign)
                counts[0] += sum(wittbasis.discover(x) is not None for x in (a,b,c))
                for j,items in enumerate(((a,c),(a,b),(a,b,c)),1):
                    p = cycles.discover(items)
                    if p is not None:
                        assert max(p.widths) == 1
                        counts[j] += 1
    print("Cycle fits of 336 singles, 112 mixed pairs, 112 same-sign pairs, 112 triples",counts)
    assert counts.tolist() == [0,0,112,112]


def verify_networks(path):
    import torch
    from examples.train import data, translate
    from wittcommon.transformer import Transformer
    torch.set_num_threads(1)
    for width in (64,1024):
        dense = Transformer(width).eval()
        dense.load_state_dict(torch.load(path/f"reverse-{width}-35.pt",map_location="cpu",
                                         weights_only=True))
        compact = Transformer.load_compact(path/f"compact-{width}.pt")
        _,x = data(35,300 if width == 64 else 100,batch=32 if width == 64 else 16)
        truth = translate(x)
        for model in (dense,compact):
            out = model.generate_cached(x)
            print(width,model.g,"cached exact matches",int((out==truth).all(1).sum()),len(x))
            assert torch.equal(out,truth)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("keep assertions enabled")
    cli = ArgumentParser()
    cli.add_argument("--directory",type=Path,default=Path("dist"))
    args = cli.parse_args()
    verify_chains()
    verify_cycles()
    verify_networks(args.directory)
