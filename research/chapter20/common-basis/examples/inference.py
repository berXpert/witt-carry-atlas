"""Paired CPU inference on the same trained weights in two layouts."""
import argparse
import platform
from pathlib import Path
from statistics import median
from time import perf_counter_ns

import torch

from examples.train import data, prefix, translate
from wittcommon.transformer import Transformer


def bench(*funcs, batches=9):
    # Warm each path, adjust repetitions to target 5ms, alternate order.
    reps, samples = [], []
    for f in funcs:
        start = perf_counter_ns()
        f()
        reps.append(max(1,min(100,5_000_000//max(1,perf_counter_ns()-start))))
        samples.append([])
    for i in range(batches):
        for j in range(len(funcs))[::1 if i%2 == 0 else -1]:
            start = perf_counter_ns()
            for _ in range(reps[j]):
                funcs[j]()
            samples[j].append((perf_counter_ns()-start)/1e6/reps[j])
    return [median(s) for s in samples]


def size(m):
    return sum(w.numel() for w in m.state_dict().values())


@torch.no_grad()
def run(path,width):
    wide = width == 1024
    _,test = data(35,100 if wide else 300,batch=16 if wide else 32)
    model = Transformer(width).eval()
    model.load_state_dict(torch.load(path/f"reverse-{width}-35.pt",map_location="cpu",
                                     weights_only=True))
    compact = model.compress()
    assert compact is not None
    name = path/f"compact-{width}.pt"
    compact.save_compact(name)
    restored = Transformer.load_compact(name)
    print(f"\nwidth {width}, recovered groups {compact.g}, worst fit {max(compact.residuals):.3g}")
    print("  state values", size(model), size(compact))
    print("  attention values",size(model.attention),size(compact.attention)+compact.fixed.numel())
    print("  compress incl. verification and repacking ms", *bench(model.compress,batches=3))
    for batch in (1,8,32):
        src = test[:batch]
        tgt = prefix(translate(src))
        ref = model(src,tgt)
        y = restored(src,tgt)
        torch.testing.assert_close(y,ref,atol=1e-4,rtol=1e-4)
        print(f"  batch {batch:2} logits max abs {(y-ref).abs().max().item():.3g}")
        a,b = bench(lambda: model(src,tgt),lambda: restored(src,tgt))
        print(f"  forward  dense {a:.6f} recovered {b:.6f} ratio {a/b:.3f}")
        if batch <= 8:
            truth = translate(src)
            assert torch.equal(restored.generate(src),truth)
            assert torch.equal(model.generate(src),truth)
            a,b = bench(lambda: model.generate(src),lambda: restored.generate(src))
            print(f"  generate dense {a:.6f} recovered {b:.6f} ratio {a/b:.3f}")
            assert torch.equal(restored.generate_cached(src),truth)
            assert torch.equal(model.generate_cached(src),truth)
            a,b = bench(lambda: model.generate_cached(src),lambda: restored.generate_cached(src))
            print(f"  cached   dense {a:.6f} recovered {b:.6f} ratio {a/b:.3f}")


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--directory",type=Path, default=Path("dist"))
    args = cli.parse_args()
    torch.set_num_threads(1)
    print(platform.machine(),platform.python_version(),torch.__version__,
          "float32 CPU, threads",torch.get_num_threads())
    print("Median milliseconds, nine alternating batches, three for setup.")
    print("Generate uses one encode and eight prefix decodes, no KV cache. Cached reuses self and cross K,V.")
    for width in (64,1024):
        run(args.directory,width)
