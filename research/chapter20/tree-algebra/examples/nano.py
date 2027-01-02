"""Optional CPU experiment against upstream karpathy/nanochat, no pretrained weights."""
import argparse
import copy
import json
import math
from pathlib import Path
from time import perf_counter

import torch
from torch.nn import functional as F
from nanochat.gpt import GPT,GPTConfig
from wittrank import Corpus
from wittalgebra.observe import capture_io, allocate_ranks, project_layers
from examples.wide import timed


REVISION = "92d63d4e8bb4df75c3b71618f31ddde2378b2bcd"


def inputs(x,y):
    # Prefix length 32, continuation input starts with the final prefix token.
    return torch.cat((x,y[:,1:]),dim=1)


def logits(m,z):
    return m(z)[:,-32:]


def train(m,c,seed,steps,lr):
    m.train()
    opt = torch.optim.AdamW(m.parameters(),lr=lr,weight_decay=.01)
    gen = torch.Generator().manual_seed(seed)
    for step in range(steps):
        x,y,t = c.batch(16,gen)
        opt.param_groups[0]["lr"] = lr*min((step+1)/40,1)*(.55+.45*math.cos(math.pi*step/steps))
        opt.zero_grad(set_to_none=True)
        z = logits(m,inputs(x,y))
        loss = F.cross_entropy(z.flatten(0,1),t.flatten())
        loss.backward()
        torch.nn.utils.clip_grad_norm_(m.parameters(),1.)
        opt.step()
    m.eval()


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
def convert(teacher,c,seed):
    modules = {name:m for name,m in teacher.named_modules() if
               name.startswith("transformer.h.") and name.endswith((".c_q",".c_k",".c_v",".c_fc",".c_proj"))}
    assert len(modules)==12
    gen = torch.Generator().manual_seed(seed)
    with capture_io(modules) as measured:
        for _ in range(16):
            x,y,_ = c.batch(16,gen)
            teacher(inputs(x,y))
    paths = {k:v.fit() for k,v in measured.items()}
    x,y,_ = c.batch(32,gen)
    z = inputs(x,y)
    base = logits(teacher,z).log_softmax(-1)
    # Allocate by response change on a training-only batch. No target labels.
    losses = {}
    for key,path in paths.items():
        name = key[0]
        choices = {}
        try:
            for r in range(4,97,4):
                replace(teacher,name,path.project(r))
                pred = logits(teacher,z).log_softmax(-1)
                choices[r] = float(F.kl_div(pred,base,log_target=True,reduction="batchmean"))
        finally:
            replace(teacher,name,modules[name])
        losses[key] = choices
    budget = sum(m.in_features*m.out_features for m in modules.values())//2
    ranks = allocate_ranks(paths,budget,losses=losses)
    student = copy.deepcopy(teacher)
    for name,m in project_layers(paths,ranks).items():
        replace(student,name,m)
    return student,{k[0]:v for k,v in ranks.items()}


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


def generate(prompt):
    m,alphabet = reload_model("dist/nano-35.pt")
    if not 2<=len(prompt)<=32 or set(prompt)-set(alphabet):
        raise ValueError("use 2 to 32 characters from "+repr(alphabet))
    result = m.generate([alphabet.index(c) for c in prompt],32,temperature=0)
    print(repr(prompt+"".join(alphabet[i] for i in result)))


def run(seed):
    c = Corpus()
    torch.manual_seed(seed)
    config = GPTConfig(sequence_len=64,vocab_size=c.vocab,n_layer=2,n_head=4,
                       n_kv_head=4,n_embd=96,window_pattern="L")
    dense = GPT(config,pad_vocab_size_to=1)
    dense.init_weights()
    t = perf_counter()
    train(dense,c,seed+1000,900,.003)
    seconds = perf_counter()-t
    before = evaluate(dense,c)
    print(seed,"dense900",before,flush=True)
    start = perf_counter()
    fitted,ranks = convert(dense,c,seed+4000)
    fit_s = perf_counter()-start
    initial = evaluate(fitted,c)
    print(seed,"immediate",initial,flush=True)
    scores = {}
    for key,m in (("dense",dense),("fitted",fitted)):
        train(m,c,seed+8000,300,.001)
        scores[key] = evaluate(m,c)
        print(seed,key,scores[key],flush=True)
    path = f"dist/nano-{seed}.pt"
    torch.save(dict(config=vars(config),state=fitted.state_dict(),ranks=ranks,
                    alphabet=c.alphabet,revision=REVISION),path)
    restored,_ = reload_model(path)
    sample = torch.arange(32).view(1,32)
    torch.testing.assert_close(restored(sample),fitted(sample),rtol=0,atol=0)
    return dict(seed=seed,source=REVISION,corpus=c.sha256,config=vars(config),ranks=ranks,
                dense900=before,immediate=initial,fit_seconds=fit_s,train_seconds=seconds,**scores)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",nargs="+",type=int,default=[35,58,81])
    cli.add_argument("--prompt",help="generate with the saved seed-35 student instead of training")
    args = cli.parse_args()
    torch.set_num_threads(1)
    if args.prompt:
        generate(args.prompt)
        raise SystemExit
    for seed in args.seeds:
        row = run(seed)
        Path(f"results/nano-{seed}.json").write_text(json.dumps(row,indent=2)+"\n")
