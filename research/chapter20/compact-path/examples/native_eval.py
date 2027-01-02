"""Evaluate packed factor pairs on the exact previous BPE checkpoints."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from time import perf_counter

import torch
from torch.nn import functional as F

from examples.large import corpus,write,evaluate,REVISION
from examples.model import reload_model
from wittstep.native import NativeProjection,backend,native_model


PREVIOUS = "aa396c731b9ae3a7704b0b1c98fc0150144cd70d"
PRIOR = Path(__file__).resolve().parents[2]/"trajectory"
if not PRIOR.is_dir():
    PRIOR = Path("../../../../witt-vela-trajectory/research/chapter20/trajectory")
DENSE = Path(__file__).resolve().parents[2]/"moving-basis"
if not DENSE.is_dir():
    DENSE = Path("../../../../witt-vela-moving-basis/research/chapter20/moving-basis")


def read(p):
    return json.loads(p.read_text())


def packed_bytes(model):
    native = [m for m in model.modules() if isinstance(m,NativeProjection)]
    assert len(native)==36
    return sum(p.nbytes for p in native)


def scores(m,c):
    r = evaluate(m,c)
    # evaluate() counts parameters alone. Packed weights are registered buffers.
    del r["params"]
    return r


@torch.no_grad()
def run(source,c,seed,modes):
    base = read(source/"results"/"budget-controls.json")["rows"][str(seed)]
    assert base["tokenizer"]==c.metadata["tokenizer"] and base["revision"]==REVISION
    assert base["corpus"]==c.metadata["sha256"]
    ref = read(source/"results"/f"budget-50-{seed}.json")
    previous = read(source/"results"/f"deploy-{seed}.json")
    path = source/"dist"/f"deploy-{seed}.pt"
    model,identifier = reload_model(path)
    assert identifier==base["tokenizer"]
    x,_ = next(c.batches("test"))
    probe = model(x)[:,-64:]
    info = dict(seed=seed,commit=PREVIOUS,checkpoint=sha256(path.read_bytes()).hexdigest(),
                tokenizer=identifier,revision=REVISION,source=base["corpus"],
                dense=base["dense"],fixed=ref["final"],simulated=previous["tuned"],
                projection_params=ref["plan"]["parameters"],config=vars(model.config))
    if seed==35:
        info["reload"] = scores(model,c)
        for split in ("valid","test"):
            assert info["reload"][split]==ref["final"][split]
    write(info,f"results/native-source-{seed}.json")
    for mode in modes:
        w,a = map(int,mode)
        begin = perf_counter()
        compressed = native_model(model,weight_bits=w,hidden_bits=a)
        elapsed = perf_counter()-begin
        size = packed_bytes(compressed)
        params = sum(p.numel() for p in compressed.parameters())
        assert params+info["projection_params"]==ref["final"]["params"]
        pred = compressed(x)[:,-64:]
        relative = float((pred-probe).norm()/probe.norm())
        kl = float(F.kl_div(pred.log_softmax(-1),probe.log_softmax(-1),log_target=True,
                            reduction="sum")/(x.size(0)*64))
        begin = perf_counter()
        out = scores(compressed,c)
        duration = perf_counter()-begin
        row = dict(mode=mode,seed=seed,backend=backend(),packed_bytes=size,
                   other_coefficient_bytes=params*4,relative=relative,kl=kl,
                   setup_s=elapsed,elapsed_s=duration,metrics=out)
        print(seed,mode,"bytes",size,"relative",round(relative,4),"test PPL",out["test"]["ppl"],
              "seconds",round(duration,3),flush=True)
        write(row,f"results/native-{mode}-{seed}.json")


if __name__=="__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--source",type=Path,default=PRIOR)
    p.add_argument("--seeds",type=int,nargs="+",default=[35,58,81,104,127,150])
    p.add_argument("--modes",choices=["88","84","48","44"],nargs="+",default=["88","84","48","44"])
    args = p.parse_args()
    torch.set_num_threads(1)
    data = corpus()
    print("backend",backend(),flush=True)
    for s in args.seeds:
        run(args.source,data,s,args.modes)
