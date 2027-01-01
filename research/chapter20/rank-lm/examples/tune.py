"""Post-training projection and recovery under equal additional data budgets."""
from pathlib import Path

import torch
from torch.nn import functional as F

from wittrank import LanguageModel
from wittrank.corpus import Corpus
from wittrank.fit import fit_model
from examples.train import evaluate,schedule


def tune(m,c,seed):
    opt = torch.optim.AdamW(m.parameters(),lr=.001,weight_decay=.01)
    rng = torch.Generator().manual_seed(8000+seed)
    initial = evaluate(m,c,"test")["ppl"]
    m.train()
    for step in range(1,301):
        src,prefix,labels = c.batch(16,rng)
        opt.param_groups[0]["lr"] = schedule(step,300)/3
        opt.zero_grad(set_to_none=True)
        logits = m(src,prefix)
        loss = F.cross_entropy(logits.flatten(0,1),labels.flatten())
        loss.backward()
        torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True)
        opt.step()
    return initial,evaluate(m,c,"valid")["ppl"],evaluate(m,c,"test")["ppl"]


def run():
    torch.set_num_threads(1)
    c = Corpus()
    print("300 updates of 512 targets, seed variant params test_before valid_after test_after")
    for seed in (35,58,81):
        dense,_ = LanguageModel.load(f"dist/dense-{seed}.pt")
        scratch,_ = LanguageModel.load(f"dist/jointFixed-{seed}.pt")
        cfg = scratch.config
        projected = fit_model(dense,cfg.groups,cfg.rank)
        assert cfg == projected.config
        uniform = fit_model(dense,4,8)
        for name,m in (("dense",dense),("from_scratch",scratch),
                       ("projected",projected),("uniform",uniform)):
            n = sum(p.numel() for p in m.parameters())
            print(seed,name,n,*(round(v,5) for v in tune(m,c,seed)),flush=True)
            if name=="projected":
                m.save(Path("dist")/f"recovered-{seed}.pt",c.alphabet)


if __name__=="__main__":
    run()
