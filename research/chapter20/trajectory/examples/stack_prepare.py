"""Cache the frozen prefix of pretrained GPT-2 for the two-layer trial."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from time import perf_counter

import torch

REV = "607a30d783dfa663caf39e06633721c8d4cfcd7e"
DIGESTS = {
    "config.json":"0daed7749b4f02b8f76240d5444551d7b08712dab4d0adb8239c56ba823bb7b4",
    "tokenizer.json":"8414cab924d8b9b33013f0d221c5862f365ee9be39c5c2bfae8a5a9e970478a6",
    "model.safetensors":"248dfc3911869ec493c76e65bf2fcf7f615828b0254c12b473182f0f81d3a707",
}
SOURCE = "86c4e6aa9db7c042ec79f339dcb96d42b0075e16b8fc2e86bf0ca57e2dc565ed"
WIDTH = 64
SCORED = 16
COUNTS = dict(train=512,valid=128,test=128)
CACHE = Path("dist/stack-cache.pt")


def load(path):
    from transformers import GPT2LMHeadModel
    from tokenizers import Tokenizer
    for name,expected in DIGESTS.items():
        if sha256((path/name).read_bytes()).hexdigest()!=expected:
            raise ValueError(f"unexpected {name}")
    model = GPT2LMHeadModel.from_pretrained(str(path),local_files_only=True,
                                            use_safetensors=True).eval().requires_grad_(False)
    assert sum(p.numel() for p in model.parameters())==124439808
    return model,Tokenizer.from_file(str(path/"tokenizer.json"))


def samples(tokenizer):
    raw = Path("dist/shakespeare.txt").read_bytes()
    assert sha256(raw).hexdigest()==SOURCE
    text = raw.decode()
    a,b = 9*len(text)//10,19*len(text)//20
    for tag,part in zip(COUNTS,(text[:a],text[a:b],text[b:])):
        ids = torch.tensor(tokenizer.encode(part).ids)
        rows = (len(ids)-1)//WIDTH
        assert rows>=COUNTS[tag]
        starts = torch.linspace(0,rows-1,COUNTS[tag]).round().long()*WIDTH
        yield tag,ids[starts[:,None]+torch.arange(WIDTH+1)]


@torch.no_grad()
def main(path):
    import transformers,tokenizers,safetensors
    torch.set_num_threads(1)
    model,tokenizer = load(path)
    t = model.transformer
    cache = dict(first_ln=t.h[-2].ln_2.state_dict(),first_mlp=t.h[-2].mlp.state_dict(),
                 last=t.h[-1].state_dict(),norm=t.ln_f.state_dict(),head=model.lm_head.weight)
    report = dict(revision=REV,files=DIGESTS,corpus=SOURCE,torch=str(torch.__version__),
                  transformers=transformers.__version__,tokenizers=tokenizers.__version__,
                  safetensors=safetensors.__version__,context=WIDTH,scored=SCORED,splits={})
    seen = []
    def capture(module,args):
        seen.append(args[0].contiguous())
    handle = t.h[-2].ln_2.register_forward_pre_hook(capture)
    for name,w in samples(tokenizer):
        seen.clear()
        final = []
        start = perf_counter()
        for ids in w.split(8):
            y = t(ids[:,:-1].contiguous(),use_cache=False).last_hidden_state
            final.append(y[:,-SCORED:].contiguous())
        cache[name] = dict(x=torch.cat(seen),y=torch.cat(final),target=w[:,-SCORED:].contiguous())
        assert cache[name]["x"].shape==(len(w),WIDTH,768)
        report["splits"][name] = dict(seconds=perf_counter()-start,rows=len(w),
                                      examples_sha256=sha256(w.numpy().tobytes()).hexdigest())
        print(name,report["splits"][name])
    handle.remove()
    torch.save(cache,CACHE)
    Path("results/stack-cache.json").write_text(json.dumps(report,indent=2)+"\n")


if __name__=="__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("model",type=Path)
    main(parser.parse_args().model)
