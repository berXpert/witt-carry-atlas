"""Prepare frozen activations with the pinned public GPT-2 small checkpoint."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from time import perf_counter

import torch
from torch.nn import functional as F


REV = "607a30d783dfa663caf39e06633721c8d4cfcd7e"
DIGESTS = {
    "config.json":"0daed7749b4f02b8f76240d5444551d7b08712dab4d0adb8239c56ba823bb7b4",
    "tokenizer.json":"8414cab924d8b9b33013f0d221c5862f365ee9be39c5c2bfae8a5a9e970478a6",
    "model.safetensors":"248dfc3911869ec493c76e65bf2fcf7f615828b0254c12b473182f0f81d3a707",
}
SOURCE = "86c4e6aa9db7c042ec79f339dcb96d42b0075e16b8fc2e86bf0ca57e2dc565ed"
ROOT = Path("dist/gpt2")
WIDTH = 64
SCORED = 16
COUNTS = dict(train=512,valid=128,test=128)


def verify(download):
    ROOT.mkdir(exist_ok=True)
    for name,expected in DIGESTS.items():
        path = ROOT/name
        if download and not path.exists():
            from urllib.request import urlopen
            from shutil import copyfileobj
            tmp = path.with_suffix(".partial")
            url = f"https://huggingface.co/openai-community/gpt2/resolve/{REV}/{name}"
            with urlopen(url,timeout=180) as r, tmp.open("wb") as dest:
                copyfileobj(r,dest)
            if sha256(tmp.read_bytes()).hexdigest()!=expected:
                raise ValueError(f"checksum mismatch on {name}")
            tmp.replace(path)
        if sha256(path.read_bytes()).hexdigest()!=expected:
            raise ValueError(f"unexpected {name}")


def samples(tokenizer):
    raw = Path("dist/shakespeare.txt").read_bytes()
    assert sha256(raw).hexdigest()==SOURCE
    text = raw.decode()
    a,b = 9*len(text)//10,19*len(text)//20
    chunks = [text[:a],text[a:b],text[b:]]
    for tag,part in zip(COUNTS,chunks):
        ids = torch.tensor(tokenizer.encode(part).ids)
        rows = (len(ids)-1)//WIDTH
        assert rows>=COUNTS[tag]
        # Equally spaced, non-overlapping 64-token target ranges.
        starts = torch.linspace(0,rows-1,COUNTS[tag]).round().long()*WIDTH
        windows = ids[starts[:,None]+torch.arange(WIDTH+1)]
        yield tag,windows,len(ids)


@torch.no_grad()
def main(download=False):
    from transformers import GPT2LMHeadModel
    import transformers,tokenizers,safetensors
    verify(download)
    torch.set_num_threads(1)
    tokenizer = tokenizers.Tokenizer.from_file(str(ROOT/"tokenizer.json"))
    model = GPT2LMHeadModel.from_pretrained(str(ROOT),local_files_only=True,
                                            use_safetensors=True).eval().requires_grad_(False)
    params = sum(p.numel() for p in model.parameters())
    assert params==124439808 and model.lm_head.weight is model.transformer.wte.weight
    last = model.transformer.h[-1].mlp.c_proj
    norm = model.transformer.ln_f
    observed = {}
    def capture(name):
        def hook(module,args):
            observed[name] = args[0][:,-SCORED:].contiguous()
        return hook
    handles = [last.register_forward_pre_hook(capture("x")),norm.register_forward_pre_hook(capture("y"))]
    weight = last.weight.T.contiguous()
    out = dict(weight=weight,bias=last.bias.clone(),norm=norm.state_dict(),head=model.lm_head.weight)
    report = dict(revision=REV,files=DIGESTS,corpus=SOURCE,torch=str(torch.__version__),
                  transformers=transformers.__version__,tokenizers=tokenizers.__version__,
                  safetensors=safetensors.__version__,params=params,context=WIDTH,
                  scored=SCORED,counts=COUNTS,checks={},splits={})

    for tag,windows,total in samples(tokenizer):
        x,y = [],[]
        start = perf_counter()
        for j,z in enumerate(windows.split(8)):
            observed.clear()
            data = z[:,:-1].contiguous()
            if j==0:
                expected = model(data,use_cache=False).logits[:,-SCORED:]
                actual = F.linear(F.layer_norm(observed['y'],(768,),norm.weight,norm.bias),
                                  model.lm_head.weight)
                diff = (expected-actual).abs().max().item()
                assert diff<1e-4
                report["checks"][tag] = diff
            else:
                model.transformer(data,use_cache=False)
            x.append(observed['x'])
            y.append(observed['y'])
        out[tag] = dict(x=torch.cat(x),y=torch.cat(y),target=windows[:,-SCORED:].contiguous())
        report["splits"][tag] = dict(tokens=total,seconds=perf_counter()-start,
                                     examples_sha256=sha256(windows.numpy().tobytes()).hexdigest())
        print(tag,report["splits"][tag],flush=True)
    for h in handles:
        h.remove()
    Path("results/gpt2-cache.json").write_text(json.dumps(report,indent=2)+"\n")
    torch.save(out,ROOT/"cache.pt")


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--download",action="store_true",help="fetch the three pinned files from Hugging Face")
    main(cli.parse_args().download)
