"""Matched 900 + 300 supervised updates with the earlier reference hashes."""
import argparse
from hashlib import sha256
import json
import math

import torch
from torch.nn import functional as F
from wittrank import Config, Corpus, LanguageModel
from witthier.model import HierarchyLM

from examples.observe import (BASE,ROOT,LIMIT,PREV,OLD,LAYERS,inspect,
                              measure,time_models,nbytes)
from examples.observe_demo import save,load

TREE = ROOT.parent/"rank-tree"
if not TREE.is_dir():
    TREE = BASE/"witt-vela-rank-tree/research/chapter20/rank-tree"


def update(m,c,rng,digest,*,first):
    m.train()
    opt = torch.optim.AdamW(m.parameters(),lr=.003,weight_decay=.01)
    trace = []
    for j in range(1,901 if first else 301):
        x,y,t = c.batch(16,rng)
        digest.update(torch.cat((x,t),dim=1).byte().numpy().tobytes())
        steps = 1200 if first else 300
        scale = j/50 if j<=50 else .55+.45*math.cos(math.pi*(j-50)/(steps-50))
        rate = .003*scale if j>50 else .003*j/50
        opt.param_groups[0]["lr"] = rate if first else rate/3
        opt.zero_grad(set_to_none=True)
        loss = F.cross_entropy(m(x,y).flatten(0,1),t.flatten())
        loss.backward()
        torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True)
        opt.step()
        if j%100==0:
            trace.append(round(loss.item(),6))
    return trace


def run(seed,c):
    torch.manual_seed(seed)
    rng = torch.Generator().manual_seed(seed+1000)
    digest = sha256()
    teacher = LanguageModel(Config(width=96))
    trace = update(teacher,c,rng,digest,first=True)
    old = json.loads((OLD/f"results/dense-{seed}.json").read_text())
    assert old["train_trace"][:9]==trace
    candidates,meta = inspect(teacher.prepare(),c,seed)
    m = candidates["sensitive"]
    assert nbytes(m)<=LIMIT
    before = measure(m,c)
    trace += update(m,c,rng,digest,first=False)
    hashes = json.loads((TREE/"results/baselines.json").read_text())["sampling"]["main"]
    assert digest.hexdigest()==hashes["windows_sha256"][str(seed)]
    path = ROOT/f"dist/observe-{seed}.pt"
    save(m,LAYERS,c.alphabet,path)
    restored,abc = load(path)
    assert abc==c.alphabet
    with torch.no_grad():
        x,y,_ = c.batch(8,rng)
        torch.testing.assert_close(m.prepare()(x,y),restored(x,y),atol=0,rtol=0)
        assert torch.equal(m.generate(x[:1]),restored.generate(x[:1]))
    models = {"observed":restored}
    for cls,name in ((LanguageModel,"dense"),(HierarchyLM,"select")):
        other,abc = cls.load(PREV/f"dist/equal-{name}-{seed}.pt")
        assert abc==c.alphabet
        models[name] = other
    scores = {k:measure(model,c) for k,model in models.items()}
    samples = time_models(models,c)
    print(seed,before["test"]["ppl"],[s["test"]["ppl"] for s in scores.values()],flush=True)
    out = dict(seed=seed,trace=trace,sha256=c.sha256,windows=digest.hexdigest(),
               scores=scores,before=before,meta=meta,timing_ms=samples)
    (ROOT/f"results/observe-equal-{seed}.json").write_text(json.dumps(out,indent=2)+"\n")


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",type=int,nargs="+",default=[35,58,81])
    args = cli.parse_args()
    torch.set_num_threads(1)
    corpus = Corpus(OLD/"dist/shakespeare.txt")
    for seed in args.seeds:
        run(seed,corpus)
