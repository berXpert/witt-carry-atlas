"""Tiny Shakespeare post-training source-attention comparisons and timings."""
import argparse
import json
import math
from pathlib import Path
import platform
from statistics import median
from time import perf_counter_ns

import torch
from torch.nn import functional as F
from wittrank import LanguageModel, Corpus
from witttree.model import TreeLM
from witthier.attention import route_model, score_count, hierarchical_attention


ROOT = Path(__file__).resolve().parents[1]
OLD = ROOT.parents[3]
LM = ROOT.parent/"rank-lm/dist"
if not LM.parent.is_dir():
    LM = OLD/"witt-vela-rank-lm/research/chapter20/rank-lm/dist"
TREE = ROOT.parent/"rank-tree/dist"
if not TREE.parent.is_dir():
    TREE = OLD/"witt-vela-rank-tree/research/chapter20/rank-tree/dist"
MODELS = ("dense", "joint8", "96-tree", "96-online")
SEEDS = (35, 58, 81)
MODES = ("full", "static1", "dynamic1", "static2", "dynamic2")


def variants(model, modes=MODES):
    for mode in modes:
        if mode == "full":
            yield mode, model
        else:
            yield mode, route_model(model, mode=mode[:-1], block=8, refine=int(mode[-1]))


def load(name, seed, corpus):
    previous = name in ("dense", "joint8")
    loader = LanguageModel if previous else TreeLM
    path = (LM if previous else TREE) / f"{name}-{seed}.pt"
    model, alphabet = loader.load(path)
    assert alphabet == corpus.alphabet
    return model.prepare()


def score(model, c, split):
    n, total, correct = 0, 0., 0
    for x, y, t in c.batches(split):
        logits = model(x, y)
        total += F.cross_entropy(logits.flatten(0, 1), t.flatten(), reduction="sum").item()
        correct += int((logits.argmax(-1) == t).sum())
        n += t.numel()
    assert n == 55712
    return dict(n=n, acc=correct/n, nll=total/n, ppl=math.exp(total/n))


def metadata(c, modes=MODES):
    counts = {m:32 if m == "full" else score_count(32, block=8, refine=int(m[-1]), mode=m[:-1])
              for m in modes}
    return dict(pytorch=str(torch.__version__), cpu=platform.machine(),
                python=platform.python_version(), threads=torch.get_num_threads(),
                sha256=c.sha256, seeds=SEEDS, block=8, context=32, width=96,
                scores_per_source_query=counts,
                logical_scores_per_window={k:4*(2*32*v+528) for k,v in counts.items()})


@torch.no_grad()
def quality(c, modes=MODES):
    rows = []
    for name in MODELS:
        for seed in SEEDS:
            model = load(name, seed, c)
            params = sum(p.numel() for p in model.parameters())
            for mode, m in variants(model,modes):
                assert sum(p.numel() for p in m.parameters()) == params
                result = {s:score(m, c, s) for s in ("valid", "test")}
                rows.append(dict(model=name, seed=seed, params=params, mode=mode, **result))
                print(name, seed, mode, *(round(v["ppl"], 5) for v in result.values()), flush=True)
    return dict(**metadata(c,modes), rows=rows)


def measure(calls):
    times = {key:[] for key in calls}
    for f in calls.values():
        f()
        f()
    for repeat in range(9):
        keys = list(calls)
        idx = repeat % len(keys)
        for key in keys[idx:] + keys[:idx]:
            t = perf_counter_ns()
            calls[key]()
            times[key].append((perf_counter_ns()-t)/1e6)
    return {k:dict(ms=v, median_ms=median(v)) for k,v in times.items()}


@torch.no_grad()
def speed(c):
    rows = []
    src, prefix, _ = c.batch(16, torch.Generator().manual_seed(42))
    for name in MODELS:
        for seed in SEEDS:
            models = dict(variants(load(name, seed, c)))
            forward = {}
            for n in (1, 16):
                calls = {k:lambda m=m: m(src[:n], prefix[:n]) for k,m in models.items()}
                forward[n] = measure(calls)
            generate = measure({k:lambda m=m: m.generate(src[:1]) for k,m in models.items()})
            for mode in MODES:
                rows.append(dict(model=name, seed=seed, mode=mode, forward1=forward[1][mode],
                                 forward16=forward[16][mode], generate32=generate[mode]))
    synthetic = []
    torch.manual_seed(35)
    # Single-head scaling at the same 24 features/head as the language model.
    for n in (32, 256, 1024, 4096):
        q, k, v = (torch.randn(1, 1, n, 24) for _ in range(3))
        block = max(8, round(math.sqrt(n)))
        calls = {"full":lambda:F.scaled_dot_product_attention(q,k,v)}
        for mode in ("static", "dynamic"):
            calls[mode] = lambda mode=mode: hierarchical_attention(q,k,v,mode=mode,block=block)
        synthetic.append(dict(length=n, block=block, refine=1,
                              routed_scores=n*score_count(n,block=block), full_scores=n*n,
                              latency=measure(calls)))
    return dict(**metadata(c), rows=rows, synthetic=synthetic)


@torch.no_grad()
def probe():
    """Measure the approximation cost of the synthetic timing exercise."""
    torch.manual_seed(35)
    lengths = (32, 256, 1024, 4096)
    rows = []

    def record(tag, q, k, v, block):
        expected = F.scaled_dot_product_attention(q,k,v)
        errors = {}
        for mode in ("static","dynamic","salient"):
            output = hierarchical_attention(q,k,v,mode=mode,block=block)
            errors[mode] = ((output-expected).norm()/expected.norm()).item()
        rows.append(dict(case=tag,length=q.size(2),block=block,
                         refine=1,relative_error=errors))

    # Draw the exact independent Gaussian examples from the timing run.
    for n in lengths:
        q, k, v = (torch.randn(1, 1, n, 24) for _ in range(3))
        block = max(8, round(math.sqrt(n)))
        record("independent",q,k,v,block)

    # The 4,096-token exercise also offers an easy and a difficult case.
    # Give each query one target key block with the same prototype, then
    # compare a distributed signal with a single salient key per block.
    centers = F.normalize(torch.randn(1,1,n//block,24),dim=-1)*math.sqrt(24)
    ids = torch.randint(n//block,(n,))
    q = centers.index_select(2,ids)
    signal = 4*centers.repeat_interleave(block,dim=2)
    record("whole_block",q,k+signal,v,block)
    signal[:,:,torch.arange(n)%block!=0,:] = 0
    record("one_key",q,k+signal,v,block)
    return dict(seed=35, channels=24, rows=rows)


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    kind = cli.add_mutually_exclusive_group()
    kind.add_argument("--speed", action="store_true")
    kind.add_argument("--probe", action="store_true")
    kind.add_argument("--salient", action="store_true")
    args = cli.parse_args()
    torch.set_num_threads(1)
    if args.salient:
        result = quality(Corpus(ROOT/"dist/shakespeare.txt"), ("salient1",))
        filename = "attention-salient.json"
    elif args.probe:
        result, filename = probe(), "attention-probe.json"
    else:
        corpus = Corpus(ROOT/"dist/shakespeare.txt")
        result = speed(corpus) if args.speed else quality(corpus)
        filename = "attention-speed.json" if args.speed else "attention.json"
    (ROOT/"results"/filename).write_text(json.dumps(result, indent=2, allow_nan=False)+"\n")
