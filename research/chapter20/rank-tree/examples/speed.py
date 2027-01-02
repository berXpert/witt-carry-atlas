"""Matched, synchronized end-to-end timings including encoder and decoder."""
import argparse
import json
from pathlib import Path
import platform
from statistics import median
from time import perf_counter_ns

import torch
from torch.nn import functional as F
from wittrank import Corpus,LanguageModel
from witttree.model import TreeLM
from witttree.recovery import RecoveredLM
from witttree.inference import MetalLM
from witttree.metal import available

from examples.baselines import PREVIOUS


def measure(f,gpu=False,n=9):
    f()
    f()
    samples = []
    for _ in range(n):
        if gpu:
            torch.mps.synchronize()
        t = perf_counter_ns()
        f()
        if gpu:
            torch.mps.synchronize()
        samples.append((perf_counter_ns()-t)/1e6)
    return dict(median=median(samples),ms=samples)


def train_ms(m,data):
    m.train()
    opt = torch.optim.AdamW(m.parameters(),lr=.0003,weight_decay=.01)
    def step():
        opt.zero_grad(set_to_none=True)
        loss = F.cross_entropy(m(*data[:2]).flatten(0,1),data[2].flatten())
        loss.backward()
        torch.nn.utils.clip_grad_norm_(m.parameters(),1.)
        opt.step()
    return measure(step)


@torch.no_grad()
def latency(m,device,data,ref):
    gpu = device=="mps"
    s,t = (x.to(device) for x in data[:2])
    a,b = m(s,t).cpu(),m.generate(s[:1]).cpu()
    diff = (a-ref[0]).abs().max().item()
    torch.testing.assert_close(a,ref[0],atol=2e-4,rtol=1e-4)
    return dict(max_abs=diff,different_ids=int((b!=ref[1]).sum()),
                state_scalars=sum(t.numel() for t in m.state_dict().values()),
                forward1=measure(lambda:m(s[:1],t[:1]),gpu),
                forward16=measure(lambda:m(s,t),gpu),
                generate32=measure(lambda:m.generate(s[:1]),gpu))


def run(previous,seed,cpu_only):
    c = Corpus()
    data = c.batch(16,torch.Generator().manual_seed(42))
    gpu = not cpu_only and available()
    out = dict(seed=seed,torch=str(torch.__version__),machine=platform.machine(),
               python=platform.python_version(),os=platform.platform(),mps=gpu,
               threads=torch.get_num_threads(),rows={})
    for d in (96,768):
        old = "wide-" if d==768 else ""
        names = ["dense","joint8","tree","replay" if d==768 else "online"]
        if d==96:
            names.insert(1,"dense64")
            names.extend(["recovered","fit-chosen"])
        for name in names:
            if name in ("dense","dense64","joint8","recovered"):
                m,alphabet = LanguageModel.load(previous/"dist"/f"{old}{name}-{seed}.pt")
            elif name=="fit-chosen":
                m,alphabet = RecoveredLM.load(f"dist/fit-chosen-{seed}.pt")
            else:
                m,alphabet = TreeLM.load(f"dist/{d}-{name}-{seed}.pt")
            assert c.alphabet==alphabet
            with torch.no_grad():
                ref = m(*data[:2]),m.generate(data[0][:1])
            key = f"{d}-{name}"
            def bench(tag,model,device):
                row = latency(model,device,data,ref)
                out["rows"][key+"-"+tag] = row
                print(key,tag,*(round(row[k]["median"],4) for k in
                                ("forward1","forward16","generate32")),
                      round(row["max_abs"],6),row["different_ids"],flush=True)
                return row
            base = bench("cpu",m,"cpu")
            if isinstance(m,(TreeLM,RecoveredLM)):
                bench("export-cpu",m.dense().prepare(),"cpu")
            if gpu:
                if isinstance(m,(TreeLM,RecoveredLM)):
                    bench("export-mps",m.dense().prepare().to("mps"),"mps")
                if isinstance(m,(TreeLM,RecoveredLM)) or name in ("joint8","recovered"):
                    tree = m if isinstance(m,(TreeLM,RecoveredLM)) else TreeLM.from_flat(m)
                    bench("metal",MetalLM(tree),"mps")
                bench("mps",m.to("mps"),"mps")
                m.cpu()
            base["train16"] = train_ms(m,data)
    Path(f"results/speed-{seed}.json").write_text(json.dumps(out,indent=2)+"\n")


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--previous",type=Path,default=PREVIOUS)
    cli.add_argument("--seed",type=int,default=35)
    cli.add_argument("--cpu-only",action="store_true")
    args = cli.parse_args()
    torch.set_num_threads(1)
    run(args.previous,args.seed,args.cpu_only)
