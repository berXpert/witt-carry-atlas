"""Compare direct and activation-calibrated factors without full matrices."""
import argparse
from hashlib import sha256
from pathlib import Path

import torch
from examples import large as lm
from examples.model import reload_model
from examples.precision_control import PRIOR,read
from examples.starts import SEEDS
from wittalgebra.observe import IOProjection
from wittdyn.precision_error import packed_weight_error


TRAJECTORY = Path(__file__).resolve().parents[2]/"trajectory"
if not TRAJECTORY.is_dir():
    TRAJECTORY = Path("../../../../witt-vela-trajectory/research/chapter20/trajectory")


def run(prior,trajectory,s):
    direct = prior/"dist"/f"run-full-{s}.pt"
    calibrated = trajectory/"dist"/f"deploy-{s}.pt"
    raw = read(prior/"results"/f"native-source-{s}.json")
    ctl = read(Path(f"results/precision-control-{s}.json"))
    assert sha256(direct.read_bytes()).hexdigest()==ctl["source"]
    assert sha256(calibrated.read_bytes()).hexdigest()==raw["checkpoint"]
    x,a = reload_model(direct)
    y,b = reload_model(calibrated)
    assert a==b==raw["tokenizer"]
    rows = {}
    for name,m in x.named_modules():
        if type(m) is IOProjection:
            other = y.get_submodule(name)
            scale = m.down.abs().amax(1)/other.down.abs().amax(1)
            assert torch.equal(scale.log2(),scale.log2().round())
            assert torch.equal(m.down/scale[:,None],other.down)
            assert torch.equal(m.up*scale,other.up) and torch.equal(m.bias,other.bias)
            d = packed_weight_error(m)
            e = packed_weight_error(other)
            assert abs(d[0]-e[0])<=1e-10*d[0]
            rows[name] = dict(norm=d[0],calibrated_norm=e[0],direct=d[1],calibrated=e[1],
                              changed=int((scale!=1).sum()),rank=len(scale))
    assert len(rows)==36
    lm.write(dict(seed=s,weight_bits=4,checkpoint=raw["checkpoint"],layers=rows),
             f"results/precision-error-{s}.json")
    print(s,len(rows),flush=True)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--source",type=Path,default=PRIOR)
    cli.add_argument("--trajectory",type=Path,default=TRAJECTORY)
    cli.add_argument("--seeds",nargs="+",type=int,default=SEEDS)
    args = cli.parse_args()
    torch.set_num_threads(1)
    for s in args.seeds:
        run(args.source,args.trajectory,s)
