"""Post-hoc replication of the earlier intervention with matched restarts."""
import argparse
from pathlib import Path
import json
import torch
from wittrank import Corpus
from examples.model import reload_model,train,evaluate,REVISION
from examples import coordinates,prepare


def run(seed):
    c = Corpus()
    model,abc = reload_model(f"dist/scale-300-{seed}.pt")
    assert abc==c.alphabet
    middle = train(model,c,seed+1000,900,.003,start=300)
    final = train(model,c,seed+8000,300,.001)
    scores = evaluate(model,c)
    row = dict(seed=seed,mode="dense-300",revision=REVISION,corpus=c.sha256,cut=300,
               middle_train=middle,train=final,final=scores)
    Path(f"results/challenge-dense-300-{seed}.json").write_text(json.dumps(row,indent=2)+"\n")
    print(seed,scores,flush=True)
    prepare.prepare(seed,300,50)
    coordinates.run(seed,300,50,["auto","balanced"])


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",nargs="+",type=int,default=[173,196,219])
    args = cli.parse_args()
    torch.set_num_threads(1)
    for seed in args.seeds:
        run(seed)
