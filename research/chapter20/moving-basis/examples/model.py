"""Optional CPU experiment against upstream karpathy/nanochat, no pretrained weights."""
from hashlib import sha256
import math
from pathlib import Path
from time import perf_counter

import torch
from torch.nn import functional as F
from nanochat.gpt import GPT,GPTConfig
from wittrank import Corpus
from statistics import median


REVISION = "92d63d4e8bb4df75c3b71618f31ddde2378b2bcd"


def inputs(x,y):
    # Prefix length 32, continuation input starts with the final prefix token.
    return torch.cat((x,y[:,1:]),dim=1)


def logits(m,z):
    return m(z)[:,-32:]


def timed(fn):
    fn()
    times = []
    for _ in range(9):
        begin = perf_counter()
        fn()
        times.append((perf_counter()-begin)*1000)
    return median(times)


def train(m,c,seed,steps,lr,*,start=0,finish=None,callback=None):
    m.train()
    opt = torch.optim.AdamW(m.parameters(),lr=lr,weight_decay=.01)
    gen = torch.Generator().manual_seed(seed)
    digest = sha256()
    trace = []
    begin = perf_counter()
    for step in range(steps if finish is None else finish):
        x,y,t = c.batch(16,gen)
        digest.update(torch.cat((x,t),dim=1).byte().numpy().tobytes())
        if step<start:
            continue
        opt.param_groups[0]["lr"] = lr*min((step+1)/40,1)*(.55+.45*math.cos(math.pi*step/steps))
        opt.zero_grad(set_to_none=True)
        z = logits(m,inputs(x,y))
        loss = F.cross_entropy(z.flatten(0,1),t.flatten())
        loss.backward()
        torch.nn.utils.clip_grad_norm_(m.parameters(),1.)
        opt.step()
        if (step+1)%100==0:
            assert torch.isfinite(loss)
            trace.append(float(loss.detach()))
        if callback is not None:
            callback(step+1,m)
    m.eval()
    return dict(seconds=perf_counter()-begin,trace=trace,windows=digest.hexdigest())


@torch.no_grad()
def evaluate(m,c):
    m.eval()
    totals = {}
    for split in ("valid","test"):
        s = n = 0
        for x,y,t in c.batches(split):
            z = logits(m,inputs(x,y))
            s += F.cross_entropy(z.flatten(0,1),t.flatten(),reduction="sum").item()
            n += t.numel()
        assert n==55712
        totals[split] = math.exp(s/n)
    totals["params"] = sum(p.numel() for p in m.parameters())
    x,y,_ = c.batch(16,torch.Generator().manual_seed(42))
    data = inputs(x,y)
    totals["batch16_ms"] = timed(lambda:m(data))
    return totals


def replace(m,name,new):
    path,attr = name.rsplit(".",1)
    setattr(m.get_submodule(path),attr,new)


@torch.no_grad()
def reload_model(path):
    from wittalgebra.observe import load_projection
    ckpt = torch.load(path,map_location="cpu",weights_only=True)
    if ckpt["revision"]!=REVISION:
        raise ValueError("unexpected nanochat revision")
    m = GPT(GPTConfig(**ckpt["config"]),pad_vocab_size_to=1)
    m.init_weights()
    for name in ckpt["ranks"]:
        weights = {k[len(name)+1:]:v for k,v in ckpt["state"].items() if k.startswith(name+".")}
        replace(m,name,load_projection(weights,[1]))
    m.load_state_dict(ckpt["state"])
    return m.eval(),ckpt["alphabet"]


def save_model(m,alphabet,filename,ranks=None):
    path = Path(filename)
    tmp = path.with_suffix(".tmp")
    torch.save(dict(config=vars(m.config),state=m.state_dict(),ranks=ranks or {},
                    alphabet=alphabet,revision=REVISION),tmp)
    tmp.replace(path)
