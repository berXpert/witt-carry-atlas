"""Generate with one fitted upstream nanochat model using only a local checkpoint."""
import argparse
from pathlib import Path

import torch
from examples.scale_model import reload_model


def generate(path,prompt):
    m,abc = reload_model(path)
    if not 2<=len(prompt)<=32 or set(prompt)-set(abc):
        raise ValueError("supply 2 to 32 characters from "+repr(abc))
    result = m.generate([abc.index(c) for c in prompt],32,temperature=0)
    print(sum(p.numel() for p in m.parameters()),"parameters")
    print(repr(prompt+"".join(abc[i] for i in result)))


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--path",type=Path,default=Path(__file__).resolve().parents[1]/"dist/scale-balanced-35.pt")
    cli.add_argument("--prompt",default="What is thy name?")
    args = cli.parse_args()
    torch.set_num_threads(1)
    generate(args.path,args.prompt)
