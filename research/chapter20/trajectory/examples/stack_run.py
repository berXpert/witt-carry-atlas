"""Two trainable GPT-2 projections with the intervening causal network live."""
import argparse
from hashlib import sha256
import json
import math
from pathlib import Path
from statistics import median
from time import perf_counter

import torch
from torch import nn
from torch.nn import functional as F
from wittmove import PairwiseBasis
from wittpath.stack import ProjectionStack,rescale_stack_
from examples.stack_prepare import CACHE,REV,SOURCE,COUNTS,SCORED

SEEDS = (35,58,81)
BATCH = 4
STEPS = 100
MODES = ("split","dense","last","first","pairs","quarter","half","twice","four")
SCALES = dict(split=1.,quarter=.25,half=.5,twice=2.,four=4.)


def linear(weights,key):
    p = weights[key+".weight"]
    m = nn.Linear(*p.shape)
    m.load_state_dict(dict(weight=p.T,bias=weights[key+".bias"]))
    return m


def norm(weights):
    m = nn.LayerNorm(768)
    m.load_state_dict(weights)
    return m


def gelu(x):
    return .5*x*(1+torch.tanh(math.sqrt(2/math.pi)*(x+.044715*x**3)))


class Tail(nn.Module):
    """Frozen GPT-2 suffix, accepting the residual before block 10's MLP."""
    def __init__(self,cache):
        super().__init__()
        first,last = cache["first_mlp"],cache["last"]
        self.first_ln = norm(cache["first_ln"])
        self.first_fc = linear(first,"c_fc")
        self.first = linear(first,"c_proj")
        self.attn_ln,self.last_ln = (norm({k:last[f"ln_{i}.{k}"] for k in ("weight","bias")})
                                     for i in (1,2))
        self.qkv = linear(last,"attn.c_attn")
        self.out = linear(last,"attn.c_proj")
        self.last_fc = linear(last,"mlp.c_fc")
        self.last = linear(last,"mlp.c_proj")
        self.norm = norm(cache["norm"])
        self.register_buffer("head",cache["head"])
        self.eval().requires_grad_(False)

    def features(self,x):
        # Earlier unscored positions affect later predictions as keys and values.
        h = x+self.first(gelu(self.first_fc(self.first_ln(x))))
        b,n,_ = h.size()
        q,k,v = (a.view(b,n,12,64).transpose(1,2)
                 for a in self.qkv(self.attn_ln(h)).chunk(3,dim=-1))
        ctx = F.scaled_dot_product_attention(q,k,v,is_causal=True)
        attended = ctx.transpose(1,2).reshape(b,n,768)
        y = h[:,-SCORED:]+self.out(attended[:,-SCORED:])
        return self.norm(y+self.last(gelu(self.last_fc(self.last_ln(y)))))

    def forward(self,x):
        return F.linear(self.features(x),self.head)


def setup(cache,mode):
    model = Tail(cache)
    if mode=="dense":
        model.first.weight.requires_grad_(True)
        model.last.requires_grad_(True)
        return model,None
    ranks = dict(first=32,last=32)
    if mode=="last":
        ranks = dict(last=64)
    elif mode=="first":
        ranks = dict(first=64)
    stack = ProjectionStack(model,ranks,train_bias=[next(reversed(ranks))])
    if mode in SCALES and mode!="split":
        rescale_stack_(model,SCALES[mode])
    return model,stack


def relative(x,y):
    return float((x-y).norm()/y.norm())


@torch.no_grad()
def evaluate(model,cache):
    scores = {}
    for k in ("valid","test"):
        part = cache[k]
        total = 0.
        for x,t in zip(part["x"].split(8),part["target"].split(8)):
            y = model(x)
            total += float(F.cross_entropy(y.flatten(0,1),t.flatten(),reduction="sum"))
        targets = part["target"].numel()
        scores[k] = dict(nll=total/targets,ppl=math.exp(total/targets),targets=targets)
    return scores


def key(mode,seed,lr):
    return f"stack-{round(lr*10000)}-{mode}-{seed}"


def train(cache,mode,seed,lr):
    torch.manual_seed(seed)
    g = torch.Generator().manual_seed(seed)
    windows = torch.randperm(COUNTS["train"],generator=g)[:BATCH*STEPS].reshape(STEPS,BATCH)
    start = perf_counter()
    model,stack = setup(cache,mode)
    setup_s = perf_counter()-start
    params = [p for p in model.parameters() if p.requires_grad]
    opt = torch.optim.AdamW(params,lr=lr,weight_decay=.01)
    control = PairwiseBasis(model,opt,interval=5) if mode=="pairs" else None
    part = cache["train"]
    probe = part["x"][windows[0]]
    with torch.no_grad():
        initial = relative(model.features(probe),part["y"][windows[0]])
        assert initial<1e-5,initial
    times,losses,events = [],[],[]
    for j,rows in enumerate(windows):
        x,target = part["x"][rows],part["target"][rows]
        opt.param_groups[0]["lr"] = lr*min(1,(j+1)/5)*(.55+.45*math.cos(math.pi*j/STEPS))
        start = perf_counter()
        opt.zero_grad(set_to_none=True)
        pred = model(x)
        value = F.cross_entropy(pred.flatten(0,1),target.flatten())
        value.backward()
        torch.nn.utils.clip_grad_norm_(params,1.,error_if_nonfinite=True)
        if control:
            control.observe()
        opt.step()
        if control:
            event = control.update()
            if event:
                events.append(event)
        times.append(perf_counter()-start)
        losses.append(float(value.detach()))
        if (j+1)%25==0:
            print(mode,seed,lr,j+1,round(sum(losses[-25:])/25,3),round(1000*median(times),2))
    final = evaluate(model,cache)
    name = key(mode,seed,lr)
    with torch.no_grad():
        y = model.features(probe)
        if stack:
            stack.merge_()
        merged = relative(model.features(probe),y)
        assert merged<1e-5
        if mode=="split" and seed==35 and lr==.0003:
            torch.save({k:getattr(model,k).state_dict() for k in ("first","last")},
                       "dist/stack-merged.pt")
    record = dict(seed=seed,lr=lr,mode=mode,revision=REV,corpus=SOURCE,
                  windows=sha256(windows.numpy().tobytes()).hexdigest(),
                  trainable=sum(p.numel() for p in params),setup_s=setup_s,
                  steps=STEPS,batch=BATCH,losses=losses,times=times,events=events,
                  initial_relative=initial,merged_relative=merged,final=final)
    Path("results",name+".json").write_text(json.dumps(record,indent=2)+"\n")
    print(name,"done",round(sum(times),3),final)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--modes",nargs="+",choices=MODES,default=MODES)
    cli.add_argument("--seeds",type=int,nargs="+",default=SEEDS)
    cli.add_argument("--lr",type=float,choices=(.0001,.0003),default=.0003)
    args = cli.parse_args()
    torch.set_num_threads(1)
    data = torch.load(CACHE,map_location="cpu",weights_only=True)
    for mode in args.modes:
        for seed in args.seeds:
            train(data,mode,seed,args.lr)
