"""Cross-check merged, adapted GPT-2 outputs using uncached Transformer forwards."""
import json
import math
from pathlib import Path

import torch
from torch.nn import functional as F
from examples.gpt2_prepare import REV,ROOT,SCORED,samples,verify
from examples.gpt2_run import logits


@torch.no_grad()
def validate():
    from transformers import GPT2LMHeadModel
    from tokenizers import Tokenizer
    torch.set_num_threads(1)
    verify(False)
    model = GPT2LMHeadModel.from_pretrained(str(ROOT),local_files_only=True,
                                            use_safetensors=True).eval()
    tokenizer = Tokenizer.from_file(str(ROOT/"tokenizer.json"))
    cache = torch.load(ROOT/"cache.pt",weights_only=True)
    merged = torch.load(ROOT/"merged.pt",weights_only=True)
    layer = model.transformer.h[-1].mlp.c_proj
    layer.weight.copy_(merged["weight"].T)
    layer.bias.copy_(merged["bias"])
    record = json.loads(Path("results/gpt2-svd-guard-35.json").read_text())
    checks = {}
    for tag,windows,_ in samples(tokenizer):
        if tag=="train":
            continue
        worst = changes = total = 0.
        for j,z in enumerate(windows.split(8)):
            h = slice(j*8,(j+1)*8)
            t = z[:,-SCORED:].flatten()
            assert torch.equal(t,cache[tag]["target"][h].flatten())
            ref = model(z[:,:-1],use_cache=False).logits[:,-SCORED:].reshape(len(t),-1)
            y = cache[tag]["y"][h].flatten(0,1)
            x = cache[tag]["x"][h].flatten(0,1)
            actual = logits(cache,y-F.linear(x,cache["weight"],cache["bias"])+F.linear(x,**merged))
            worst = max(worst,(actual-ref).abs().max().item())
            changes += int((actual.argmax(-1)!=ref.argmax(-1)).sum())
            total += F.cross_entropy(ref,t,reduction="sum").item()
        nll = total/(len(windows)*SCORED)
        delta = abs(nll-record["final"][tag]["nll"])
        assert delta<1e-5 and worst<.001
        checks[tag] = dict(worst=worst,changes=int(changes),nll=nll,ppl=math.exp(nll),delta=delta)
        print(tag,checks[tag],flush=True)
    Path("results/gpt2-merged.json").write_text(json.dumps(dict(revision=REV,checks=checks),indent=2)+"\n")


if __name__=="__main__":
    validate()
