"""Three-way 900 + 300 continuation and independent 1,500-step dense check."""
import argparse
import copy
from hashlib import sha256
import json

import torch
from torch.nn import functional as F
from wittrank import Config, Corpus, LanguageModel
from witttree.model import projections
from witthier.model import HierarchyLM, moments
from witthier.search import Hierarchy
from examples.train import ROOT, OLD, TREE, SEEDS, schedule, evaluate, tune


GROUPS = (8,4,4,8,2)
RANKS = (0,0,18,0,18)


def update(model, corpus, rng, digest, *, prefix):
    model.train()
    optimizer = torch.optim.AdamW(model.parameters(),lr=.003,weight_decay=.01)
    trace = []
    for j in range(1,901 if prefix else 301):
        x,y,t = corpus.batch(16,rng)
        digest.update(torch.cat((x,t),dim=1).byte().numpy().tobytes())
        rate = schedule(j,1200,.003) if prefix else schedule(j,300,.003)/3
        optimizer.param_groups[0]["lr"] = rate
        optimizer.zero_grad(set_to_none=True)
        loss = F.cross_entropy(model(x,y).flatten(0,1),t.flatten())
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(),1.,error_if_nonfinite=True)
        optimizer.step()
        if j%100==0:
            trace.append(round(loss.item(),6))
    return trace


def record(model, corpus, seed, name, *, save=True):
    params = sum(p.numel() for p in model.parameters())
    extra = sum(b.numel()*b.element_size() for b in model.buffers() if b is not model.fixed)
    row = dict(params=params,index_bytes=extra,coefficient_and_index_bytes=4*params+extra)
    if isinstance(model,HierarchyLM):
        row["layout"] = model.layout
        row["changed"] = [f"{i}.{name}" for i,name,p in projections(model)
                          if p.hierarchy!=Hierarchy.identity(p.i,p.o,p.g)]
        assert params==87425 and extra==9216
    if save:
        path = ROOT/"dist"/f"equal-{name}-{seed}.pt"
        model.save(path,corpus.alphabet)
        loaded, alphabet = type(model).load(path)
        assert alphabet==corpus.alphabet
        with torch.no_grad():
            x,y,_ = next(corpus.batches("valid",size=4))
            torch.testing.assert_close(loaded(x,y),model.prepare()(x,y),atol=0,rtol=0)
        model = loaded
    for split in ("valid","test"):
        row[split] = evaluate(model,corpus,split)
        assert row[split]["n"]==55712
    print(seed,name,params,extra,row["valid"]["ppl"],row["test"]["ppl"],flush=True)
    return row


def run(seed, corpus):
    torch.manual_seed(seed)
    generator = torch.Generator().manual_seed(seed+1000)
    dense = LanguageModel(Config(width=96))
    h = sha256()
    trace = update(dense,corpus,generator,h,prefix=True)
    state = generator.get_state()
    dense.prepare()
    calibration = torch.Generator().manual_seed(9000+seed)
    cov = moments(dense,(corpus.batch(32,calibration)[:2] for _ in range(8)))
    rows = {}
    for name in ("dense","fixed","select"):
        model = copy.deepcopy(dense) if name=="dense" else HierarchyLM.from_dense(
            dense,GROUPS,RANKS,method=name,covariances=cov,seed=seed)
        stream = h.copy()
        continuation = update(model,corpus,torch.Generator().set_state(state),stream,prefix=False)
        rows[name] = dict(**record(model,corpus,seed,name),
                          windows_sha256=stream.hexdigest(),tail_trace=continuation)
    # Archived checkpoints and their measurements enter only after training.
    hashes = json.loads((TREE/"results/baselines.json").read_text())["sampling"]["main"]
    assert all(x["windows_sha256"]==hashes["windows_sha256"][str(seed)] for x in rows.values())
    for name in ("joint8","dense"):
        log = json.loads((OLD/"results"/f"{name}-{seed}.json").read_text())
        original,abc = LanguageModel.load(OLD/"dist"/f"{name}-{seed}.pt")
        assert abc==corpus.alphabet
        key = "dense1200" if name=="dense" else "joint8"
        row = record(original,corpus,seed,key,save=False)
        for split in ("valid","test"):
            assert abs(row[split]["ppl"]-log[split]["ppl"])<1e-5
        rows[key] = row
        if name=="dense":
            assert trace==log["train_trace"][:9]
            tune(original,corpus,seed)
            rows["dense1500"] = record(original,corpus,seed,"dense1500")
    for line in (OLD/"results/tune.txt").read_text().splitlines():
        if line.startswith(f"{seed} dense "):
            valid,test = map(float,line.split()[-2:])
            assert abs(valid-rows["dense1500"]["valid"]["ppl"])<1e-5
            assert abs(test-rows["dense1500"]["test"]["ppl"])<1e-5
            break
    else:
        raise AssertionError("missing reference dense recovery")
    report = dict(seed=seed,sha256=corpus.sha256,groups=GROUPS,ranks=RANKS,
                  prefix_steps=900,tail_steps=300,targets_per_step=512,
                  calibration_windows=256,prefix_trace=trace,rows=rows)
    (ROOT/"results"/f"equal_steps-{seed}.json").write_text(json.dumps(report,indent=2)+"\n")


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",nargs="+",type=int,default=SEEDS)
    args = cli.parse_args()
    torch.set_num_threads(1)
    c = Corpus(ROOT/"dist/shakespeare.txt")
    for seed in args.seeds:
        run(seed,c)
