"""Live biasless nanochat compatibility check. No held-out evaluation."""
from hashlib import sha256
import json
from pathlib import Path
import torch
from torch.nn import functional as F
from wittrank import Corpus
from wittpath.stack import ProjectionStack
from examples.model import inputs,logits,reload_model,REVISION


def main():
    torch.set_num_threads(1)
    path = Path("dist/scale-300-35.pt")
    model,abc = reload_model(path)
    model.requires_grad_(False)
    c = Corpus()
    assert abc==c.alphabet
    g = torch.Generator().manual_seed(35+34000)
    probe = inputs(*c.batch(4,g)[:2])
    ranks = {f"transformer.h.{i}.mlp.c_proj":16 for i in (2,3)}
    ref = model(probe)
    stack = ProjectionStack(model,ranks,linear_like=ranks)
    with torch.no_grad():
        start = float((model(probe)-ref).norm()/ref.norm())
    params = list(stack.parameters())
    opt = torch.optim.AdamW(params,lr=.0003)
    for _ in range(8):
        x,y,t = c.batch(16,g)
        opt.zero_grad(set_to_none=True)
        loss = F.cross_entropy(logits(model,inputs(x,y)).flatten(0,1),t.flatten())
        loss.backward()
        assert all(p.grad is not None and p.grad.norm()>0 for p in params)
        torch.nn.utils.clip_grad_norm_(params,1.,error_if_nonfinite=True)
        opt.step()
    del opt
    with torch.no_grad():
        trained = model(probe)
        delta = float((trained-ref).norm()/ref.norm())
        stack.merge_()
        error = float((model(probe)-trained).norm()/trained.norm())
    assert start<1e-5 and error<1e-5 and delta>1e-5
    report = dict(revision=REVISION,corpus=c.sha256,sha256=sha256(path.read_bytes()).hexdigest(),
                  ranks=ranks,steps=8,trainable=sum(p.numel() for p in params),
                  initial=start,change=delta,merged=error)
    Path("results/stack-native.json").write_text(json.dumps(report,indent=2)+"\n")
    print(report)


if __name__=="__main__":
    main()
