"""Replay the paired training streams and compare last positions or projection costs."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from time import perf_counter

import torch
from torch.nn import functional as F
from examples import large as lm
from examples.starts import digest,SEEDS
from examples.model import reload_model,save_model
from wittstep.suffix import suffix_logits
from wittalgebra.observe import IOProjection


def logits(m,x,mode):
    if mode in ("full","bias","naive"):
        policy = {"full":True,"bias":"bias","naive":False}[mode]
        return suffix_logits(m,x,lm.SPAN,stable=policy)
    return m(x)[:,-lm.SPAN:]


def update(m,opt,b,j,mode):
    import math
    opt.param_groups[0]["lr"] = lm.LR*min((j+1)/30,1)*(.55+.45*math.cos(math.pi*j/lm.TOTAL))
    opt.zero_grad(set_to_none=True)
    z = logits(m,b[0],mode)
    loss = F.cross_entropy(z.flatten(0,1),b[1].flatten())
    loss.backward()
    torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True)
    opt.step()
    return float(loss.detach())


def run(seed,c,mode):
    meta = json.loads(Path("results/previous.json").read_text())["rows"][str(seed)]
    src = "start"
    m,tok = reload_model(f"dist/{src}-{seed}.pt")
    assert tok==meta["tokenizer"]==c.metadata["tokenizer"]
    initial = digest(m)
    info = {}
    if mode in ("fold","associate","future"):
        from examples.reduce import prepare
        m,info = prepare(m,c,seed,mode)
    m.train()
    gen = torch.Generator().manual_seed(seed+1000)
    opt = torch.optim.AdamW(m.parameters(),lr=lm.LR,weight_decay=.01)
    stream = sha256()
    losses = []
    start = perf_counter()
    for j in range(lm.TOTAL):
        b = c.batch(lm.BATCH,gen)
        if j<lm.CUT:
            continue
        for x in b:
            stream.update(x.numpy().tobytes())
        losses.append(update(m,opt,b,j,mode))
        if (j+1)%40==0:
            print(seed,mode,j+1,losses[-1],round(perf_counter()-start,2),flush=True)
    elapsed = perf_counter()-start
    assert stream.hexdigest()==meta["windows"]
    m.eval()
    final = lm.evaluate(m,c)
    name = f"run-{mode}-{seed}"
    ranks = {k:len(a.down) if a.down is not None else 0 for k,a in m.named_modules()
             if isinstance(a,IOProjection)}
    save_model(m,tok,f"dist/{name}.pt",ranks)
    ref = meta["block"]
    h = digest(m)
    row = dict(seed=seed,mode=mode,windows=stream.hexdigest(),initial=initial,
               train_s=elapsed,losses=losses,final=final,digest=h,
               identical=h==meta["block_digest"],same_scores=final==ref,info=info)
    lm.write(row,f"results/{name}.json")
    print(name,row["identical"],row["same_scores"],final["test"]["ppl"],flush=True)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",nargs="+",type=int,default=SEEDS)
    cli.add_argument("--modes",nargs="+",choices=("full","bias","naive","fold",
                     "associate","future","plain"),default=["full"])
    args = cli.parse_args()
    torch.set_num_threads(1)
    c = lm.corpus()
    for s in args.seeds:
        for mode in args.modes:
            run(s,c,mode)
