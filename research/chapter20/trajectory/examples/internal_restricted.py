"""Hold the affected vocabulary at the previous 256 entries as a control."""
import argparse
from copy import deepcopy
from hashlib import sha256
import json
import math
from pathlib import Path
from time import perf_counter

import gguf
import torch
from torch.nn import functional as F
from wittmove import subset_nll
from wittpath.internal import InternalAdapter
from examples.internal_cache import RECORD,locate
from examples.internal_fit import rows
from examples.internal_report import SEEDS


def prepare(cache):
    reader = gguf.GGUFReader(str(locate()))
    tensors = {t.name:t for t in reader.tensors}
    assert "output.weight" not in tensors
    t = tensors["token_embd.weight"]
    head = torch.from_numpy(gguf.quants.dequantize(t.data[cache["vocab"]],t.tensor_type))
    norm = torch.from_numpy(tensors["output_norm.weight"].data.copy())
    eps = json.loads(RECORD.read_text())["epsilon"]
    def project(h):
        return F.linear(F.rms_norm(h,(2560,),norm,eps),head)
    out = {}
    for split in ("train","valid","test"):
        x,h,y,nll,_ = rows(split)
        _,z,idx,offset,native = cache["splits"][split]
        remap = torch.full((151936,),256,dtype=torch.long)
        remap[cache["vocab"]] = torch.arange(256)
        assert torch.equal(remap[y],idx) and torch.equal(nll,native)
        out[split] = x,h,project(h),z,idx,offset
    return project,out


def objective(m,project,block):
    x,h,old,z,y,offset = block
    return subset_nll(project(m(x,h))-old,(z,y,offset)).double().mean()


def run(seed,rank,project,data):
    torch.manual_seed(seed)
    gen = torch.Generator().manual_seed(seed+1000)
    m = InternalAdapter(9728,2560,rank,gain=3.75)
    opt = torch.optim.AdamW(m.parameters(),lr=.0005)
    trace = []
    best = math.inf
    start = perf_counter()
    for step in range(1,81):
        if step==17:
            opt = torch.optim.AdamW(m.parameters(),lr=.0005)
        ids = torch.randint(len(data["train"][0]),(64,),generator=gen)
        opt.zero_grad(set_to_none=True)
        objective(m,project,[t[ids] for t in data["train"]]).backward()
        torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True)
        opt.step()
        if step%8==0:
            with torch.no_grad():
                valid = float(objective(m,project,data["valid"]))
            trace.append([step,valid])
            if valid<best:
                best,selected,state = valid,step,deepcopy(m.state_dict())
    elapsed = perf_counter()-start
    with torch.no_grad():
        last = float(objective(m,project,data["test"]))
        m.load_state_dict(state)
        test = float(objective(m,project,data["test"]))
    result = dict(seed=seed,rank=rank,params=sum(p.numel() for p in m.parameters()),step=selected,
                  trace=trace,valid_ppl=math.exp(best),test_ppl=math.exp(test),
                  last_ppl=math.exp(last),elapsed=elapsed)
    print(seed,rank,selected,result["test_ppl"],round(elapsed,2),flush=True)
    return result


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument("cache",type=Path,help="previous qwen-repeat-instruct.pt cache")
    args = cli.parse_args()
    torch.set_num_threads(1)
    project,data = prepare(torch.load(args.cache,weights_only=True,mmap=True))
    results = [run(seed,k,project,data) for seed in SEEDS for k in (2,4)]
    output = dict(cache=sha256(args.cache.read_bytes()).hexdigest(),runs=results)
    Path("results/internal-restricted.json").write_text(json.dumps(output,indent=2)+"\n")


if __name__=="__main__":
    main()
