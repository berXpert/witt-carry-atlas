"""Check gradients and full-model predictions of merged adapters against the cache."""
import argparse
import json
import math
from pathlib import Path

import torch
from torch.nn import functional as F
from examples.stack_prepare import load,samples,CACHE,SCORED
from examples.stack_run import setup,relative


def verify(path):
    torch.set_num_threads(1)
    model,tokenizer = load(path)
    cache = torch.load(CACHE,map_location="cpu",weights_only=True)
    merged = torch.load("dist/stack-merged.pt",map_location="cpu",weights_only=True)
    trial = json.loads(Path("results/stack-3-split-35.json").read_text())
    tail,_ = setup(cache,"dense")
    layers = {"first":model.transformer.h[-2].mlp.c_proj,
              "last":model.transformer.h[-1].mlp.c_proj}
    for k,m in layers.items():
        getattr(tail,k).load_state_dict(merged[k])
        m.weight.detach().copy_(merged[k]["weight"].T)
        m.bias.detach().copy_(merged[k]["bias"])
        m.weight.requires_grad_(True)
        m.bias.requires_grad_(k=="last")

    def uncached(z):
        y = model.transformer(z[:,:-1].contiguous(),use_cache=False).last_hidden_state
        return model.lm_head(y[:,-SCORED:])

    report = {}
    for tag,windows in samples(tokenizer):
        part = cache[tag]
        assert torch.equal(windows[:,-SCORED:],part["target"])
        if tag=="train":
            # Live gradients from both locations after a full uncached forward.
            actual = uncached(windows[:4])
            cached = tail(part["x"][:4])
            for y in (actual,cached):
                F.cross_entropy(y.flatten(0,1),part["target"][:4].flatten()).backward()
            errors = {}
            for k,m in layers.items():
                errors[k] = relative(getattr(tail,k).weight.grad,m.weight.grad.T)
            errors["bias"] = relative(tail.last.bias.grad,layers["last"].bias.grad)
            print("gradient errors",errors)
            assert max(errors.values())<1e-4
            report["gradients"] = errors
            continue
        with torch.no_grad():
            worst,total,changes = 0.,0.,0
            for j,z in enumerate(windows.split(8)):
                rows = slice(j*8,(j+1)*8)
                full = uncached(z)
                cached = tail(part["x"][rows])
                worst = max(worst,float((full-cached).abs().max()))
                changes += int((full.argmax(-1)!=cached.argmax(-1)).sum())
                total += float(F.cross_entropy(full.flatten(0,1),part["target"][rows].flatten(),
                                               reduction="sum"))
            nll = total/part["target"].numel()
            delta = abs(nll-trial["final"][tag]["nll"])
            report[tag] = dict(nll=nll,ppl=math.exp(nll),delta=delta,
                               max_logit=worst,argmax_changes=changes)
            print(tag,report[tag])
            assert delta<1e-5 and worst<1e-3
    Path("results/stack-verify.json").write_text(json.dumps(report,indent=2)+"\n")


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("model",type=Path)
    verify(cli.parse_args().model)
