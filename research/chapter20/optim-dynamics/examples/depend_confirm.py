"""Test suffix calibration on fresh batches after the span sweep."""
from copy import deepcopy
from time import perf_counter
import torch
from torch.nn import functional as F

from examples import large as lm
from examples.depend import SEEDS, batches
from examples.model import reload_model, REVISION
from examples.starts import digest
from wittdyn.depend import calibrate_suffix


def run(seed, width, c):
    data, h = batches(c,seed)
    source, tok = reload_model(f"dist/start-{seed}.pt")
    assert tok == c.metadata["tokenizer"]
    source.window_sizes = [(width,0)]*6
    other = deepcopy(source.train())
    start = perf_counter()
    x,t = data[-1]
    chosen = calibrate_suffix(other,x,[126],t[:, -1:])
    setup = perf_counter()-start
    models = [source, other]
    options = [torch.optim.AdamW(m.parameters(),lr=.00015,weight_decay=.01) for m in models]
    trace = []
    for x,t in data[:-1]:
        logits = []
        for j,m in enumerate(models):
            opt = options[j]
            opt.zero_grad(set_to_none=True)
            z = m(x)[:, -1:] if j==0 else chosen(x)
            loss = F.cross_entropy(z[:,0],t[:, -1])
            loss.backward()
            torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True)
            opt.step()
            logits.append(z.detach())
        def same(key):
            for p,q in zip(source.parameters(),other.parameters(),strict=True):
                if key=="parameters":
                    a,b = p,q
                elif key=="gradients":
                    a,b = p.grad,q.grad
                else:
                    a,b = options[0].state[p][key],options[1].state[q][key]
                if not torch.equal(a,b):
                    return False
            return True
        row = {k:same(k) for k in ("parameters","gradients","exp_avg","exp_avg_sq","step")}
        row["logits"] = torch.equal(*logits)
        trace.append(row)
    record = dict(seed=seed,width=width,windows=h,span=chosen.span,fit_s=setup,trace=trace,
                  full=digest(source),calibrated=digest(other))
    print(seed,width,chosen.span,record["full"]==record["calibrated"],flush=True)
    return record


if __name__=="__main__":
    torch.set_num_threads(1)
    corpus = lm.corpus()
    rows = [run(s,w,corpus) for s in SEEDS for w in (128,4)]
    lm.write(dict(revision=REVISION,rows=rows),"results/depend-confirm.json")
