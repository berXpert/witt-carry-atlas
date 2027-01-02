"""Interleaved one-thread measurement with pre-drawn matched training windows."""
from copy import deepcopy
import json
from pathlib import Path
from statistics import median
from time import perf_counter

import torch
from examples import large as lm
from examples.model import reload_model
from examples.runs import logits, update
from examples.starts import digest
from wittstep.products import reassociate,fold_expensive


def benchmark(c,s,rounds=24):
    dense,tok = reload_model(f"dist/large-prefix-{s}.pt")
    block,tok2 = reload_model(f"dist/start-{s}.pt")
    assert tok==tok2==c.metadata["tokenizer"]
    chosen = json.loads(Path(f"results/run-future-{s}.json").read_text())["info"]["search"]["chosen"]
    nets = dict(dense=dense,dense_suffix=deepcopy(dense),block=block,
                full=deepcopy(block),bias=deepcopy(block),associate=reassociate(block),
                fold=fold_expensive(block),future=fold_expensive(block,names=chosen))
    policy = {k:("full" if k=="dense_suffix" else "plain" if k=="dense" else k) for k in nets}
    opts = {k:torch.optim.AdamW(m.parameters(),lr=lm.LR,weight_decay=.01) for k,m in nets.items()}
    gen = torch.Generator().manual_seed(s+1000)
    windows = [c.batch(lm.BATCH,gen) for _ in range(lm.CUT+rounds+2)][lm.CUT:]
    results = {}
    for phase in ("score","train"):
        times = {k:[] for k in nets}
        for m in nets.values():
            m.train(phase=="train")
        for j,b in enumerate(windows):
            keys = list(nets)
            a = j%len(keys)
            order = keys[a:]+keys[:a]
            for k in order:
                m,mode,opt = nets[k],policy[k],opts[k]
                if phase=="score":
                    with torch.no_grad():
                        start = perf_counter()
                        logits(m,b[0],mode)
                        elapsed = perf_counter()-start
                else:
                    start = perf_counter()
                    update(m,opt,b,j+lm.CUT,mode)
                    elapsed = perf_counter()-start
                if j>=2:
                    times[k].append(elapsed*1000)
        results[phase] = times
        print(s,phase,{k:round(median(v),2) for k,v in times.items()},flush=True)
    hashes = {k:digest(m) for k,m in nets.items()}
    results.update(seed=s,steps=rounds+2,digests=hashes)
    assert hashes["dense"]==hashes["dense_suffix"] and hashes["block"]==hashes["full"]
    lm.write(results,f"results/speed-{s}.json")


if __name__=="__main__":
    torch.set_num_threads(1)
    corpus = lm.corpus()
    for s in (35,58,81):
        benchmark(corpus,s)
