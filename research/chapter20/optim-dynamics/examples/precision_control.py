"""Load matched controls and directly pack the prior FP32 continuation."""
from argparse import ArgumentParser
from hashlib import sha256
import json
from pathlib import Path

import torch
from examples import large as lm
from examples.model import reload_model
from examples.starts import SEEDS,digest
from wittstep.native import backend,native_model,NativeProjection


PRIOR = Path(__file__).resolve().parents[2]/"compact-path"
if not PRIOR.is_dir():
    PRIOR = Path("../../../../witt-vela-compact-path/research/chapter20/compact-path")
COMMIT = "0d2c21e8ae8c2739e0c85adb855113f8c98002bc"


def read(path):
    return json.loads(path.read_text())


def archive(source,c,s):
    prior = source/"results"
    ref = read(prior/f"run-full-{s}.json")
    meta = read(Path("results/previous.json"))["rows"][str(s)]
    raw = read(prior/f"native-source-{s}.json")
    path = source/"dist"/f"run-full-{s}.pt"
    m,tok = reload_model(path)
    assert c.metadata["tokenizer"]==tok==meta["tokenizer"]==raw["tokenizer"]
    assert c.metadata["sha256"]==raw["source"]==meta["corpus"]
    assert ref["seed"]==s and ref["identical"] and ref["windows"]==meta["windows"]
    assert digest(m)==ref["digest"]==meta["block_digest"]
    assert ref["final"]==meta["block"]==raw["fixed"] and raw["dense"]==meta["dense"]
    assert digest(reload_model(f"dist/start-{s}.pt")[0])==ref["initial"]
    controls = {}
    for bits in (8,4):
        old = read(prior/f"native-{bits}8-{s}.json")
        assert old["seed"]==s and old["backend"]==backend()
        packed = native_model(m,weight_bits=bits)
        size = sum(a.nbytes for a in packed.modules() if isinstance(a,NativeProjection))
        other = sum(a.numel()*a.element_size() for a in packed.parameters())
        assert size==old["packed_bytes"] and other==old["other_coefficient_bytes"]
        scores = lm.evaluate(packed,c)
        del scores["params"]
        print(s,bits,scores["test"]["ppl"],old["metrics"]["test"]["ppl"],flush=True)
        controls[bits] = dict(direct=scores,calibrated=old["metrics"],bytes=size+other)
    row = dict(commit=COMMIT,seed=s,backend=backend(),initial=ref["initial"],
               source=sha256(path.read_bytes()).hexdigest(),reference=ref["digest"],
               windows=ref["windows"],losses=ref["losses"],controls=controls)
    lm.write(row,f"results/precision-control-{s}.json")


@torch.no_grad()
def distance(source,s):
    """Endpoint displacement relative to the previous FP32 training move."""
    def load(file):
        m,_ = reload_model(file)
        flat = torch.cat([w.detach().flatten() for w in m.parameters()]).double()
        return flat,digest(m)

    initial,start = load(f"dist/start-{s}.pt")
    base,reference = load(source/"dist"/f"run-full-{s}.pt")
    record = read(Path(f"results/precision-control-{s}.json"))
    assert start==record["initial"] and reference==record["reference"]
    # Use paired tensor sums for all three quadratic forms, avoiding the
    # independent long accumulators of vector_norm and BLAS dot.
    def norm(x):
        return float(x.square().sum().sqrt())

    move = base-initial
    rows = {}
    for mode in ("eight","four","late"):
        title = f"precision-{mode}-{s}"
        point,final = load(f"dist/{title}.pt")
        assert final==read(Path(f"results/{title}.json"))["digest"]
        delta = point-initial
        rows[mode] = dict(digest=final,norm=norm(delta),
                          distance=norm(point-base),dot=float((move*delta).sum()))
    lm.write(dict(seed=s,reference=reference,norm=norm(move),modes=rows),
             f"results/precision-distance-{s}.json")


if __name__=="__main__":
    cli = ArgumentParser()
    cli.add_argument("--source",type=Path,default=PRIOR)
    cli.add_argument("--seeds",nargs="+",type=int,default=SEEDS)
    cli.add_argument("--distance",action="store_true")
    args = cli.parse_args()
    torch.set_num_threads(1)
    if args.distance:
        for s in args.seeds:
            distance(args.source,s)
    else:
        c = lm.corpus()
        backend()
        for s in args.seeds:
            archive(args.source,c,s)
