"""Does extending the live suffix recover exact single-position gradients?"""
import torch
from torch.nn import functional as F

from examples import large as lm
from examples.depend import SEEDS, batches
from examples.model import reload_model, REVISION
from examples.starts import digest
from wittstep.suffix import suffix_logits


SPANS = (1,2,3,4,5,6,7,8,16,32,64,96,127)


def backward(m, batch, span):
    x,y = batch
    m.zero_grad(set_to_none=True)
    z = m(x) if span is None else suffix_logits(m,x,span,stable=True)
    z = z[:,-1,:]
    F.cross_entropy(z,y[:,-1]).backward()
    return z.detach(), {k:p.grad for k,p in m.named_parameters()}


def audit(m, batch):
    scores, grad = backward(m, batch, None)
    rows = {}
    for span in SPANS:
        z, g = backward(m, batch, span)
        changed = {k:float((g[k]-a).abs().max()) for k,a in grad.items()
                   if not torch.equal(g[k],a)}
        rows[span] = dict(logits=float((z-scores).abs().max()), gradients=len(changed),
                          grad=max(changed.values(),default=0.),
                          worst=max(changed,key=changed.get) if changed else None)
    return rows


def run():
    c = lm.corpus()
    records = []
    for s in SEEDS:
        data, h = batches(c,s)
        for kind, name in (("dense","large-prefix"), ("floor","start")):
            m,t = reload_model(f"dist/{name}-{s}.pt")
            assert t == c.metadata["tokenizer"]
            for width in (128,4):
                m.window_sizes = [(width,0)]*len(m.transformer.h)
                rows = audit(m.train(),data[0])
                records.append(dict(seed=s, kind=kind, checkpoint=digest(m), windows=h, width=width,
                                    spans=rows))
                print(s,kind,width,[n for n,row in rows.items() if row["grad"]],flush=True)
    lm.write(dict(revision=REVISION, torch=torch.__version__, records=records),
             "results/depend-round.json")


if __name__ == "__main__":
    torch.set_num_threads(1)
    run()
