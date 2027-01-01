"""Compare the bundled trained checkpoints on a prompt without downloading data."""
import argparse
from pathlib import Path

import torch
from wittrank import LanguageModel
from witttree.model import TreeLM
from witttree.recovery import RecoveredLM


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("prompt",nargs="?",default="To be, or to be ")
    cli.add_argument("--steps",type=int,default=32)
    args = cli.parse_args()
    torch.set_num_threads(1)
    for name,loader in (("dense",LanguageModel),("joint8",LanguageModel),
                        ("96-online",TreeLM),("fit-flat",LanguageModel),
                        ("fit-chosen",RecoveredLM)):
        path = Path(__file__).resolve().parents[1]/"dist"/f"{name}-35.pt"
        model,alphabet = loader.load(path)
        if not 1<=len(args.prompt)<=model.config.context or set(args.prompt)-set(alphabet):
            cli.error("supply 1 to 32 characters from "+repr(alphabet))
        if not 1<=args.steps<=model.config.context:
            cli.error("steps must be between 1 and 32")
        ids = torch.tensor([[alphabet.index(c) for c in args.prompt]])
        generated = model.generate(ids,args.steps)
        print(name,sum(p.numel() for p in model.parameters()),
              repr(args.prompt+"".join(alphabet[t] for t in generated[0].tolist())))


if __name__=="__main__":
    main()
