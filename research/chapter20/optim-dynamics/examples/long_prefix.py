"""Prepare a shared 240-step larger nanochat checkpoint per seed."""
import argparse
from hashlib import sha256
import math
from pathlib import Path
from time import perf_counter

import torch
from examples import large as lm
from examples.long_text import LongCorpus
from examples.model import save_model,REVISION

BATCH,WIDTH,DEPTH,HEADS = 4,512,6,8
CUT,TOTAL,LR = 240,720,.0015


def draw(c,gen,digest):
    x,t = c.batch(BATCH,gen)
    for a in (x,t):
        digest.update(a.numpy().tobytes())
    return x,t


def optimizer(m):
    return torch.optim.AdamW(m.train().parameters(),lr=LR,weight_decay=.01)


def step(m,opt,b,j,*,loss_fn=lm.loss):
    opt.param_groups[0]["lr"] = LR*min((j+1)/30,1)*(.55+.45*math.cos(math.pi*j/TOTAL))
    opt.zero_grad(set_to_none=True)
    v = loss_fn(m,b)
    v.backward()
    torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True)
    opt.step()
    return float(v.detach())


def prepare(c,s):
    torch.manual_seed(s)
    cfg = lm.GPTConfig(sequence_len=128,vocab_size=c.vocab,n_layer=DEPTH,n_head=HEADS,
                       n_kv_head=HEADS,n_embd=WIDTH,window_pattern="L")
    model = lm.GPT(cfg,pad_vocab_size_to=1)
    model.init_weights()
    print("prefix",s,sum(p.numel() for p in model.parameters()),flush=True)
    opt = optimizer(model)
    gen = torch.Generator().manual_seed(s+1000)
    h = sha256()
    losses,times = [],[]
    for j in range(CUT):
        b = draw(c,gen,h)
        t = perf_counter()
        losses.append(step(model,opt,b,j))
        times.append(perf_counter()-t)
        if (j+1)%40==0:
            print("prefix",s,j+1,round(sum(times),2),round(sum(losses[-40:])/40,4),flush=True)
    model.zero_grad(set_to_none=True)
    path = Path(f"dist/long-prefix-{s}.pt")
    save_model(model.eval(),c.metadata["tokenizer"],path)
    out = dict(seed=s,revision=REVISION,config=vars(cfg),batch=BATCH,cut=CUT,total=TOTAL,peak_lr=LR,
               params=sum(p.numel() for p in model.parameters()),loss=losses,seconds=times,
               tokenizer=c.metadata["tokenizer"],digest=sha256(path.read_bytes()).hexdigest(),
               windows=h.hexdigest())
    lm.write(out,f"results/long-prefix-{s}.json")


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",nargs="+",type=int,default=[35,58,81])
    torch.set_num_threads(1)
    windows = LongCorpus()
    for seed in cli.parse_args().seeds:
        prepare(windows,seed)
