"""Matched timing and rescoring on the three paired character models per family."""
import argparse
import json
from pathlib import Path
import platform
from statistics import median
from time import perf_counter_ns

import torch
from wittrank import LanguageModel,Corpus
from witttree.model import TreeLM
from witttree.inference import MetalLM
from witttree.metal import available
from witthier.model import HierarchyLM
from witthier.inference import PackedLM
from examples.rewire import ROOT,SEEDS,RANK,evaluate


LM = ROOT.parent/"rank-lm"
if not LM.is_dir():
    LM = ROOT.parents[3]/"witt-vela-rank-lm/research/chapter20/rank-lm"
PREV = ROOT.parent/"learn-tree"
if not PREV.is_dir():
    PREV = ROOT.parents[3]/"witt-vela-learn-tree/research/chapter20/learn-tree"
MODELS = {"dense":(LM,LanguageModel),"joint8":(LM,LanguageModel),
          "96-online":(RANK,TreeLM),"equal-select":(PREV,HierarchyLM),
          "rewire-tree-static":(ROOT,HierarchyLM),
          "rewire-tree-interleave":(ROOT,HierarchyLM),
          "rewire-tree-interleave_random":(ROOT,HierarchyLM)}


def measure(calls,gpu):
    samples = {k:[] for k in calls}
    for f in calls.values():
        f()
        f()
    for trial in range(9):
        keys = list(calls)
        j = trial%len(keys)
        for k in keys[j:]+keys[:j]:
            if gpu:
                torch.mps.synchronize()
            t = perf_counter_ns()
            calls[k]()
            if gpu:
                torch.mps.synchronize()
            samples[k].append((perf_counter_ns()-t)/1e6)
    return {k:dict(median=median(v),ms=v) for k,v in samples.items()}


@torch.no_grad()
def benchmark(cpu_only):
    c = Corpus(ROOT/"dist/shakespeare.txt")
    x,y,_ = c.batch(16,torch.Generator().manual_seed(42))
    rows = []
    for seed in SEEDS:
        for name,(folder,cls) in MODELS.items():
            m,abc = cls.load(folder/"dist"/f"{name}-{seed}.pt")
            assert abc==c.alphabet
            score = evaluate(m,c,"test")
            if name.startswith("rewire-"):
                old = json.loads((ROOT/"results"/f"{name}-{seed}.json").read_text())
                assert abs(old["test"]["ppl"]-score["ppl"])<1e-5
            ref,ids = m(x,y),m.generate(x[:1])
            versions = {"cpu":m}
            if name=="rewire-tree-interleave":
                versions["export"] = m.dense().prepare()
            if available() and not cpu_only:
                if name=="dense":
                    versions["mps"] = m.dense().prepare().to("mps")
                elif cls is HierarchyLM:
                    versions["metal"] = PackedLM(m)
                else:
                    versions["metal"] = MetalLM(TreeLM.from_flat(m) if name=="joint8" else m)
            for key,network in versions.items():
                gpu = key in ("metal","mps")
                a,b = (x.to("mps"),y.to("mps")) if gpu else (x,y)
                z = network(a,b).cpu()
                torch.testing.assert_close(z,ref,atol=1.5e-4,rtol=1e-4)
                ms = measure({"forward1":lambda:network(a[:1],b[:1]),
                              "forward16":lambda:network(a,b),
                              "generate32":lambda:network.generate(a[:1])},gpu)
                delta = (network.generate(a[:1]).cpu()!=ids).sum().item()
                rows.append(dict(seed=seed,name=name,device=key,test=score,
                                 max_abs=float((z-ref).abs().max()),different_ids=delta,**ms))
            print(seed,name,round(score["ppl"],5),flush=True)
    return dict(python=platform.python_version(),torch=str(torch.__version__),
                machine=platform.machine(),threads=1,sha256=c.sha256,rows=rows)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--cpu-only",action="store_true")
    args = cli.parse_args()
    torch.set_num_threads(1)
    out = benchmark(args.cpu_only)
    (ROOT/"results/speed.json").write_text(json.dumps(out,indent=2)+"\n")
