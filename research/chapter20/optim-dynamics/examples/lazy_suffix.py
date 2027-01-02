"""Replay full historical 240-step continuations, including final flush and scoring."""
from hashlib import sha256
import json
import math
from pathlib import Path
import torch

from examples import large as lm
from examples.starts import digest
from examples.model import reload_model
from wittdyn.lazy import LazyEmbeddings


def historical(s,c):
    ref = json.loads(Path("results/previous.json").read_text())["rows"][str(s)]
    m,tok = reload_model(f"dist/start-{s}.pt")
    assert tok==ref["tokenizer"]==c.metadata["tokenizer"]
    initial = digest(m)
    m.train()
    gen = torch.Generator().manual_seed(s+1000)
    lazy = LazyEmbeddings(m)
    opt = torch.optim.AdamW(lazy.other_parameters,lr=lm.LR,weight_decay=.01)
    stream = sha256()
    seen = set()
    counts = []
    for j in range(lm.TOTAL):
        b = c.batch(lm.BATCH,gen)
        if j<lm.CUT:
            continue
        for x in b:
            stream.update(x.numpy().tobytes())
        ids = set(b[0].flatten().tolist())
        seen.update(ids)
        counts.append([len(ids),len(seen)])
        lr = lm.LR*min((j+1)/30,1)*(.55+.45*math.cos(math.pi*j/lm.TOTAL))
        opt.param_groups[0]["lr"] = lr
        m.zero_grad(set_to_none=True)
        lazy.prepare(b[0])
        loss = lm.loss(m,b)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True)
        opt.step()
        lazy.step(lr,verify=False)
        if (j+1)%60==0:
            print(s,j+1,loss.detach().item(),flush=True)
    pre = lazy.work.copy()
    lazy.flush()
    m.eval()
    final = lm.evaluate(m,c)
    row = dict(seed=s,initial=initial,counts=counts,windows=stream.hexdigest(),work=pre,
               vocab=lazy.size,flushed=lazy.work,final=final,digest=digest(m))
    lm.write(row,f"results/lazy-suffix-{s}.json")
    assert row["windows"]==ref["windows"]
    print(s,row["digest"]==ref["block_digest"],final==ref["block"],flush=True)


if __name__=="__main__":
    torch.set_num_threads(1)
    c = lm.corpus()
    for seed in (35,58,81):
        historical(seed,c)
