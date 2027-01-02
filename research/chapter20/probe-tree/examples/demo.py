"""Run with installed wheels. No corpus, downloads or sibling worktrees needed."""
import argparse
from pathlib import Path
from time import perf_counter

import torch
from wittprobe import fit_products
from examples.products import hidden


@torch.no_grad()
def recover(n):
    if n<16 or n&(n-1):
        raise ValueError("use a power of two of at least 16")
    reference,_ = hidden(n,35,symmetric=True)
    start = perf_counter()
    tree,report = fit_products(lambda x:reference(x),n,symmetric=True,tie=True)
    cost = perf_counter()-start
    size = sum(t.numel()*t.element_size() for t in tree.state_dict().values())
    print(f"{n:,} channels, {len(tree.factors)} levels, inferred leaf width {tree.leaf}")
    print(f"{report.forward} forward products including {report.validation} checks in {cost:.3f} s")
    print(f"{size:,} stored bytes, {4*n*n/size:,.1f}x smaller than dense float32")
    print(f"Worst relative check error {max(report.relative_errors):.3g}")


@torch.no_grad()
def language(prompt):
    from witthier.model import HierarchyLM
    weights = Path(__file__).resolve().parents[1]/"dist"
    for variant in ("interleave","interleave_random"):
        model,alphabet = HierarchyLM.load(weights/f"rewire-tree-{variant}-35.pt")
        if not 1<=len(prompt)<=model.config.context or set(prompt)-set(alphabet):
            raise ValueError("supply 1 to 32 characters from "+repr(alphabet))
        src = torch.tensor([[alphabet.index(c) for c in prompt]])
        result = model.prepare().generate(src)
        print(variant,repr(prompt+"".join(alphabet[i] for i in result[0].tolist())))


if __name__=="__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--width",type=int,default=4096)
    cli.add_argument("--prompt",help="also generate with both seed-35 models")
    cli.add_argument("--mixed",action="store_true",help="also run a 512-wide mixed-rank recovery")
    args = cli.parse_args()
    torch.set_num_threads(1)
    recover(args.width)
    if args.mixed:
        from examples.blind import trial
        mixed = trial(512,35)
        print(f"Recovered {mixed['nodes']} groups with ranks 1 to 4")
    if args.prompt:
        language(args.prompt)
