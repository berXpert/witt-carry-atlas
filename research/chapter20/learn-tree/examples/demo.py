"""Small offline demonstration of both discovery paths and model inference."""
import argparse
from pathlib import Path
from time import perf_counter

import numpy as np
import torch
from witttree import TreeProjection,levels
from witthier import fit_entries
from examples.sketch import Oracle


@torch.no_grad()
def hidden(n):
    torch.manual_seed(35)
    if n<16 or n&(n-1):
        raise ValueError("use a power of two of at least 16")
    hs = levels(n//8)
    source = TreeProjection(n,n,n//8,{h:1 for h in hs})
    for edge in source.edges.values():
        edge.up.normal_(std=len(hs)**-.5)
    labels = np.random.default_rng(1035).permutation(n)
    read = Oracle(source,labels)
    begin = perf_counter()
    op = fit_entries(read,n,leaf=None)
    elapsed = perf_counter()-begin
    print(f"Width {n:,}, inferred {op.projection.g:,} leaves in {elapsed:.3f} s including fit")
    size = sum(t.numel()*t.element_size() for t in op.state_dict().values())
    print(f"{read.requests:,} entries requested, {size:,} bytes stored, {4*n*n/size:,.1f}x reduction")
    x = torch.randn(n)
    reference = source(x[labels.argsort()])[labels]
    y = op(x)
    error = float((y-reference).norm()/reference.norm())
    print(f"Relative output error {error:.3g}")
    assert error<1e-5


@torch.no_grad()
def models(prompt):
    from wittrank import LanguageModel
    from witthier.model import HierarchyLM
    from witthier.attention import route_model

    weights = Path(__file__).resolve().parents[1]/"dist"
    for model in ("equal-dense1500","learned_flat_active","select_bytes_active","equal-select"):
        cls = LanguageModel if model=="equal-dense1500" else HierarchyLM
        m,alphabet = cls.load(weights/f"{model}-35.pt")
        if not 1<=len(prompt)<=m.config.context or set(prompt)-set(alphabet):
            raise ValueError("use 1 to 32 characters from "+repr(alphabet))
        x = torch.tensor([[alphabet.index(c) for c in prompt]])
        def show(net,name):
            y = net.generate(x,32)
            result = "".join(alphabet[i] for i in y[0].tolist())
            print(name,repr(prompt+result))
        show(m,model)
        if model=="select_bytes_active":
            show(route_model(m,mode="salient").prepare(),"routed")


if __name__=="__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--width",type=int,default=4096)
    cli.add_argument("--prompt",help="also generate using the local seed-35 checkpoints")
    args = cli.parse_args()
    torch.set_num_threads(1)
    hidden(args.width)
    if args.prompt:
        models(args.prompt)
