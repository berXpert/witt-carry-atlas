"""Replay the previous 300-step recovery with three matched projection fits."""
import argparse
import json
from pathlib import Path

import torch
from torch.nn import functional as F
from wittrank import Corpus, LanguageModel, fit_model

from examples.train import evaluate, schedule
from witttree.recovery import RecoveredLM


def recover(model,corpus,seed):
    opt = torch.optim.AdamW(model.parameters(),lr=.001,weight_decay=.01)
    rng = torch.Generator().manual_seed(8000+seed)
    before = evaluate(model,corpus,"test")
    model.train()
    for step in range(1,301):
        x,y,t = corpus.batch(16,rng)
        opt.param_groups[0]["lr"] = schedule(step,300,.003)/3
        opt.zero_grad(set_to_none=True)
        loss = F.cross_entropy(model(x,y).flatten(0,1),t.flatten())
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(),1.,error_if_nonfinite=True)
        opt.step()
    return dict(before=before,valid=evaluate(model,corpus,"valid"),
                test=evaluate(model,corpus,"test"))


def run(checkpoints):
    torch.set_num_threads(1)
    corpus = Corpus()
    rows = []
    for seed in (35,58,81):
        dense,alphabet = LanguageModel.load(checkpoints/f"dense-{seed}.pt")
        previous,_ = LanguageModel.load(checkpoints/f"jointFixed-{seed}.pt")
        cfg = previous.config
        assert alphabet==corpus.alphabet
        for name in ("chosen","even","flat"):
            if name=="flat":
                m = fit_model(dense,cfg.groups,cfg.ranks)
            else:
                m = RecoveredLM.from_dense(dense,cfg.groups,cfg.ranks,even=name=="even")
            assert m.config==cfg
            params = sum(p.numel() for p in m.parameters())
            assert params==89729
            result = recover(m,corpus,seed)
            path = Path("dist")/f"fit-{name}-{seed}.pt"
            m.save(path,alphabet)
            loaded,abc = type(m).load(path)
            assert abc==alphabet
            assert evaluate(loaded,corpus,"test")==result["test"]
            if name=="flat":
                archived,_ = LanguageModel.load(checkpoints/f"recovered-{seed}.pt")
                ref = evaluate(archived,corpus,"test")
                result["archived_test"] = ref
                assert abs(ref["ppl"]-result["test"]["ppl"])<1e-5
            rows.append(dict(seed=seed,name=name,params=params,groups=cfg.groups,
                             rank=cfg.ranks,layout=getattr(m,"layout",None),**result))
            print(seed,name,*(result[k]["ppl"] for k in ("before","valid","test")),flush=True)
    Path("results/recovery.json").write_text(json.dumps(
        dict(steps=300,batch=16,context=32,corpus_sha256=corpus.sha256,rows=rows),
        indent=2)+"\n")


if __name__=="__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--checkpoints",type=Path,required=True)
    run(parser.parse_args().checkpoints)
