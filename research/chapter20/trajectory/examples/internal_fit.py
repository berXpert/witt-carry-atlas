"""Full-vocabulary Qwen3 last-FFN adaptation from real llama.cpp activations."""
import argparse
from copy import deepcopy
import json
import math
from pathlib import Path
from time import perf_counter

import gguf
import torch
from torch.nn import functional as F
from wittpath.internal import InternalAdapter
from wittmove import PairwiseBasis
from examples.internal_cache import BASE,RECORD,locate


def head(device):
    """Dequantize the tied Q6_K output projection in blocks to bound peak memory."""
    reader = gguf.GGUFReader(str(locate()))
    tensors = {t.name:t for t in reader.tensors}
    assert "output.weight" not in tensors
    out = tensors["token_embd.weight"]
    assert tuple(out.shape)==(2560,151936)
    norm = torch.from_numpy(tensors["output_norm.weight"].data.copy())
    w = torch.empty((151936,2560),dtype=torch.float16,device=device)
    for i in range(0,len(w),2048):
        z = gguf.quants.dequantize(out.data[i:i+2048],out.tensor_type)
        w[i:i+len(z)].copy_(torch.from_numpy(z),non_blocking=False)
    return w,norm


def logits(weights,h,eps):
    w,norm = weights
    final = F.rms_norm(h,(h.size(-1),),norm,eps)
    return F.linear(final.to(w),w).float()


def rows(split):
    return torch.load(BASE/(split+".pt"),weights_only=True,mmap=True)


@torch.no_grad()
def evaluate(weights,eps,split,model=None):
    x,h,y,nll,top = rows(split)
    pred = []
    losses = []
    for i in range(0,len(x),256):
        s = slice(i,i+256)
        z = logits(weights,h[s] if model is None else model(x[s],h[s]),eps)
        losses.append(F.cross_entropy(z,y[s].to(z.device),reduction="none").cpu())
        pred.append(z.argmax(1).cpu())
    loss = torch.cat(losses)
    return dict(nll=float(loss.double().mean()),ppl=math.exp(float(loss.double().mean())),
                native_ppl=math.exp(float(nll.double().mean())),
                changed=int((torch.cat(pred)!=top).sum()),max_nll_error=float((loss-nll).abs().max()))


def train(weights,metadata,seed,mode):
    torch.manual_seed(seed)
    x,h,y,_,_ = rows("train")
    eps = metadata["epsilon"]
    gen = torch.Generator().manual_seed(seed+1000)
    rank = 4 if mode!="small" else 2
    model = InternalAdapter(9728,2560,rank,gain=3.75)
    opt = torch.optim.AdamW(model.parameters(),lr=.0005)
    controller = None
    trace,events = [],[]
    best = math.inf
    train_s = 0.
    start = perf_counter()
    for j in range(1,81):
        tick = perf_counter()
        if j==17:
            opt = torch.optim.AdamW(model.parameters(),lr=.0005)
            if mode=="pairs":
                controller = PairwiseBasis(model,opt,interval=4)
        ids = torch.randint(len(x),(64,),generator=gen)
        opt.zero_grad(set_to_none=True)
        z = logits(weights,model(x[ids],h[ids]),eps)
        loss = F.cross_entropy(z,y[ids].to(z.device))
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(),1.,error_if_nonfinite=True)
        if controller:
            controller.observe()
        opt.step()
        if controller:
            with torch.no_grad():
                before = model(x[:16],h[:16])
                event = controller.update()
                if event:
                    change = float((model(x[:16],h[:16])-before).norm()/before.norm())
                    assert change<1e-5
                    events.append(dict(step=j,rotated=event["rotated"],change=change))
        train_s += perf_counter()-tick
        if j%8==0:
            valid = evaluate(weights,eps,"valid",model)
            trace.append([j,valid["nll"]])
            if valid["nll"]<best:
                best,state,step = valid["nll"],deepcopy(model.state_dict()),j
    last = evaluate(weights,eps,"test",model)
    model.load_state_dict(state)
    test = evaluate(weights,eps,"test",model)
    torch.save(state,BASE/f"{mode}-{seed}.pt")
    result = dict(seed=seed,mode=mode,rank=rank,params=sum(p.numel() for p in model.parameters()),
                  step=step,trace=trace,valid_ppl=math.exp(best),test_ppl=test["ppl"],last_ppl=last["ppl"],
                  train_s=train_s,elapsed=perf_counter()-start,events=events)
    print(mode,seed,step,round(math.exp(best),4),round(test["ppl"],4),
          round(last["ppl"],4),round(train_s,3),round(result["elapsed"],3),flush=True)
    Path(f"results/internal-{mode}-{seed}.json").write_text(json.dumps(result,indent=2)+"\n")


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",type=int,nargs="+",default=[104,127,150,173,196,219])
    cli.add_argument("--modes",choices=("fixed","pairs","small"),nargs="+",default=["fixed","pairs","small"])
    args = cli.parse_args()
    torch.set_num_threads(1)
    metadata = json.loads(RECORD.read_text())
    start = perf_counter()
    weights = head("mps")
    print("head",round(perf_counter()-start,2),flush=True)
    check = {}
    for split in ("valid","test"):
        row = evaluate(weights,metadata["epsilon"],split)
        print(split,row,flush=True)
        assert abs(row["nll"]-metadata["splits"][split]["nll"])<.005
        check[split] = row
    Path("results/internal-baseline.json").write_text(json.dumps(check,indent=2)+"\n")
    for seed in args.seeds:
        for mode in args.modes:
            train(weights,metadata,seed,mode)


if __name__=="__main__":
    main()
