"""Evaluate an unchanged-coordinate option on the original training-only folds."""
from pathlib import Path
import json
from statistics import mean
import torch

from wittrank import Corpus
from examples.coordinates import loss, sample
from examples.model import reload_model
from wittlearn import discover_coordinates


def main():
    corpus = Corpus()
    results = {}
    for cut,percent in ((900,50),(900,25),(300,50)):
        seeds = [35,58,81,104,127,150]
        if percent==50:
            seeds += [173,196,219]
        for s in seeds:
            key = f"{cut}-{percent}-{s}"
            model,abc = reload_model("dist/initial-"+key+".pt")
            assert abc==corpus.alphabet
            cal,a = sample(corpus,s+12000,16,12)
            trial,b = sample(corpus,s+13000,8,10)
            score,c = sample(corpus,s+14000,16,8)
            _,info = discover_coordinates(model,loss,cal,trial=trial,score=score,methods=("original",),
                                          lr=.0005 if cut==900 else .002)
            results[key] = dict(scores=info.scores["original"],hashes=[a,b,c])
            print(key,mean(info.scores["original"]),flush=True)
    Path("results/unchanged.json").write_text(json.dumps(results,indent=2)+"\n")


if __name__=="__main__":
    torch.set_num_threads(1)
    main()
