"""Rerun the previous recovery baselines, all combinations and synchronized timing."""
import argparse
import json
import platform
from statistics import median
from time import perf_counter_ns

import torch
from wittrank import Corpus,LanguageModel
from witttree.recovery import RecoveredLM
from witttree.inference import MetalLM
from witttree.metal import available

from witthier.model import HierarchyLM
from witthier.attention import route_model
from witthier.inference import PackedLM
from examples.train import ROOT,OLD,TREE,SEEDS,VARIANTS,evaluate


def load(name,seed):
    if name=="old_tree":
        return RecoveredLM.load(TREE/"dist"/f"fit-chosen-{seed}.pt")
    if name in ("dense","joint8","recovered"):
        return LanguageModel.load(OLD/"dist"/f"{name}-{seed}.pt")
    loader = LanguageModel if name=="equal-dense1500" else HierarchyLM
    return loader.load(ROOT/"dist"/f"{name}-{seed}.pt")


def combine(m,mode):
    if mode=="full":
        return m
    return route_model(m,mode=mode[:-1],block=8,refine=int(mode[-1])).prepare()


@torch.no_grad()
def quality(c):
    rows = []
    modes = ("full","static1","dynamic1","salient1","dynamic2")
    for seed in SEEDS:
        for name in ("dense","joint8","equal-dense1500","recovered","old_tree",*VARIANTS):
            m,abc = load(name,seed)
            assert abc==c.alphabet
            params = sum(p.numel() for p in m.parameters())
            size = sum(t.numel()*t.element_size() for t in m.state_dict().values())
            for mode in modes if name in ("select_active","select_bytes_active",
                                           "learned_flat_active","equal-dense1500") else ("full",):
                network = combine(m,mode)
                metrics = {split:evaluate(network,c,split) for split in ("valid","test")}
                if mode=="full" and name in VARIANTS:
                    ref = json.loads((ROOT/"results"/f"{name}-{seed}.json").read_text())
                    for split in ("valid","test"):
                        assert abs(metrics[split]["ppl"]-ref[split]["ppl"])<1e-5
                assert metrics["test"]["n"]==55712
                rows.append(dict(seed=seed,name=name,mode=mode,params=params,
                                 state_bytes=size,**metrics))
            print(seed,name,flush=True)
    return rows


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
def speed(c,cpu_only):
    x,y,_ = c.batch(16,torch.Generator().manual_seed(42))
    accelerator = available() and not cpu_only
    rows = []
    for seed in SEEDS:
        for name in ("equal-dense1500","recovered","old_tree","learned_flat_active",
                     "select_active","select_bytes_active"):
            model,_ = load(name,seed)
            for mode in (("full","salient1","dynamic1") if name=="select_bytes_active" else ("full",)):
                m = combine(model,mode)
                ref,ids = m(x,y),m.generate(x[:1])
                versions = {"cpu":m}
                if name=="select_bytes_active" and mode=="full":
                    versions["export"] = m.dense().prepare()
                if accelerator:
                    if isinstance(m,HierarchyLM):
                        versions["metal"] = PackedLM(m)
                    elif isinstance(m,RecoveredLM):
                        versions["metal"] = MetalLM(m)
                    elif name=="recovered":
                        from witttree.model import TreeLM
                        versions["metal"] = MetalLM(TreeLM.from_flat(m))
                    else:
                        versions["mps"] = m.dense().prepare().to("mps")
                for key,network in versions.items():
                    gpu = key in ("metal","mps")
                    a,b = (x.to("mps"),y.to("mps")) if gpu else (x,y)
                    z = network(a,b).cpu()
                    torch.testing.assert_close(z,ref,atol=.00015,rtol=.0001)
                    delta = (network.generate(a[:1]).cpu()!=ids).sum().item()
                    ms = measure({"forward1":lambda:network(a[:1],b[:1]),
                                  "forward16":lambda:network(a,b),
                                  "generate32":lambda:network.generate(a[:1])},gpu)
                    rows.append(dict(seed=seed,name=name,mode=mode,device=key,
                                     max_abs=float((z-ref).abs().max()),different_ids=delta,**ms))
            print(seed,name,flush=True)
    return rows


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--speed",action="store_true")
    cli.add_argument("--cpu-only",action="store_true")
    args = cli.parse_args()
    torch.set_num_threads(1)
    c = Corpus(ROOT/"dist/shakespeare.txt")
    key = "latency" if args.speed else "quality"
    rows = speed(c,args.cpu_only) if args.speed else quality(c)
    out = dict(torch=str(torch.__version__),machine=platform.machine(),
               sha256=c.sha256,python=platform.python_version(),threads=1,rows=rows)
    (ROOT/"results"/f"{key}.json").write_text(json.dumps(out,indent=2)+"\n")
