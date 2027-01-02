"""Seeded continuation with a matched upstream nanochat and a local BPE vocabulary."""
import argparse
import math
from hashlib import sha256
from pathlib import Path

import torch
from tokenizers import Tokenizer

from examples.model import reload_model


def tokenizer(path):
    if path.is_file():
        return Tokenizer.from_file(str(path))
    from examples.large import corpus
    return corpus().tokenizer


@torch.no_grad()
def generate(path,t,prompt,steps,temperature=0.,seed=42,native=False):
    model,identifier = reload_model(path)
    if sha256(t.to_str().encode()).hexdigest()!=identifier:
        raise ValueError("tokenizer differs from the one used to train the model")
    if native:
        from wittstep import native_model
        model = native_model(model)
    tokens = t.encode(prompt).ids
    if not tokens or steps<1 or len(tokens)+steps>model.config.sequence_len:
        raise ValueError("provide a nonempty prompt and continuation within the context")
    if not math.isfinite(temperature) or temperature<0:
        raise ValueError("use a finite nonnegative temperature")
    tokens.extend(list(model.generate(tokens,steps,temperature=temperature,seed=seed)))
    return t.decode(tokens)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--path",type=Path,help="defaults to run-full-35, or deploy-35 in native mode")
    cli.add_argument("--native",action="store_true",help="pack factors for 8-bit CPU inference")
    cli.add_argument("--tokenizer",type=Path,default=Path("dist/large-vocab.json"))
    cli.add_argument("--save-tokenizer",action="store_true")
    cli.add_argument("--prompt",default="What is thy name?")
    cli.add_argument("--steps",type=int,default=16)
    cli.add_argument("--temperature",type=float,default=.9,help="zero uses greedy decoding")
    cli.add_argument("--seed",type=int,default=42)
    args = cli.parse_args()
    torch.set_num_threads(1)
    tok = tokenizer(args.tokenizer)
    path = args.path or Path("dist/deploy-35.pt" if args.native else "dist/run-full-35.pt")
    result = generate(path,tok,args.prompt,args.steps,args.temperature,args.seed,args.native)
    if args.save_tokenizer:
        tok.save(str(args.tokenizer),pretty=False)
    print(repr(result))
