"""Short-budget scaling control. Reuse the small validation allocation."""
import json
from pathlib import Path
import time

import torch
from torch.nn import functional as F

from wittrank import Config,LanguageModel
from wittrank.corpus import Corpus
from examples.benchmark import latency,train_ms
from examples.train import configuration,evaluate,schedule


def run(name,c,seed,steps=256):
    # No selection on the wide test split. Multiply width and ranks by eight.
    layout = json.loads(Path(f"results/allocation-{seed}.json").read_text())
    small = configuration(name,layout)
    cfg = Config(width=768,groups=small.groups,rank=tuple(r*8 for r in small.ranks))
    torch.manual_seed(seed)
    rng = torch.Generator().manual_seed(seed+1000)
    m = LanguageModel(cfg)
    opt = torch.optim.AdamW(m.parameters(),lr=.001,weight_decay=.01)
    print(name,cfg,sum(p.numel() for p in m.parameters()),flush=True)
    start = time.perf_counter()
    for step in range(1,steps+1):
        src,prefix,target = c.batch(8,rng)
        opt.param_groups[0]["lr"] = schedule(step,steps)/3
        opt.zero_grad(set_to_none=True)
        logits = m(src,prefix)
        loss = F.cross_entropy(logits.flatten(0,1),target.flatten())
        loss.backward()
        torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True)
        opt.step()
        if step%64==0:
            print("  step",step,"train loss",loss.item(),flush=True)
    print("  training s",time.perf_counter()-start,flush=True)
    print("  valid",evaluate(m,c,"valid"),flush=True)
    print("  test",evaluate(m,c,"test"),flush=True)
    m.save(f"dist/wide-{name}-{seed}.pt",c.alphabet)


def speed(name,c,seed):
    m,_ = LanguageModel.load(f"dist/wide-{name}-{seed}.pt")
    batch = c.batch(16,torch.Generator().manual_seed(42))
    with torch.no_grad():
        ref = m.dense()
        a,b = m(*batch[:2]),ref(*batch[:2])
        print("  export max logit error", (a-b).abs().max().item())
        torch.testing.assert_close(a,b,rtol=1e-4,atol=1e-4)
    print("  forward_1 forward_16 generate_cached_1 step_16")
    print(" ",*latency(m,*batch[:2]),train_ms(m,*batch),flush=True)


if __name__=="__main__":
    torch.set_num_threads(1)
    c = Corpus()
    print("Width 768, 256 steps, batch 8, 65,536 targets, CPU float32 one thread")
    for seed in (35,58,81):
        print("seed",seed,flush=True)
        for name in ("dense","joint8"):
            run(name,c,seed)
            speed(name,c,seed)
