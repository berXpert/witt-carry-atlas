"""Recompute the signed-coordinate census and positive controls from JSON."""
import json
from pathlib import Path
from statistics import median,mean
import math

SEEDS = (35,58,81,104,127,150)
ROOT = Path(__file__).resolve().parents[1]/"results"


def read(name):
    return json.loads((ROOT/f"orbit-{name}.json").read_text())


def times(rows,n_forward,n_step):
    names = rows[0].keys()
    averages = {}
    for name in names:
        group = [r[name] for r in rows]
        for z in group:
            for k in ("norm","loss","forward_ms","update_ms"):
                assert len(z[k])==(n_forward if k=="forward_ms" else n_step)
                assert all(math.isfinite(v) and v>0 for v in z[k])
        fwd = median(median(z["forward_ms"]) for z in group)
        step = median(mean(z["update_ms"]) for z in group)
        averages[name] = fwd,step
        print(name,"forward / update ms",round(fwd,5),round(step,5))
    print("logical / physical ratios",*[round(a/b,4) for a,b in
        zip(averages["logical"],averages["physical"])])
    print("median paired ratios",*[round(median(fn(r["logical"][k])/fn(r["physical"][k])
           for r in rows),4) for k,fn in (("forward_ms",median),("update_ms",mean))])


def main():
    census = read("census")
    refs = {(r["tag"],r["seed"]):r for r in census["rows"]}
    assert set(refs)=={(k,s) for k in ("large-student","budget-50") for s in SEEDS}|{("deploy",35)}
    assert len(refs)==len(census["rows"])==13
    assert len({r["tokenizer"] for r in refs.values()})==1
    layers = [v for r in refs.values() for v in r["layers"].values()]
    assert len(layers)==468 and sum(v["width"] for v in layers)==62880
    assert all(v["saved"]==v["dead"]==0 for v in layers)
    print("13 checkpoints, 468 layers, 62880 coordinate observations, 0 signed copies")
    print("median scan seconds",median(r["scan_s"] for r in refs.values()))

    trials = read("factors")
    for dtype in ("torch.float32","torch.float64"):
        chosen = [r for r in trials if r["dtype"]==dtype]
        print(dtype)
        assert tuple(r["seed"] for r in chosen)==SEEDS[:3]
        for r in chosen:
            assert r["params"]==dict(logical=738816,physical=185856,naive=185856)
            assert [v["step"] for v in r["gaps"]]==[0,1,8,24,48]
            assert min(r["samples"]["physical"]["norm"])>.025
            assert r["gaps"][-1]["naive"]>.4
            assert max(z["physical"] for z in r["gaps"])<(1e-5 if dtype.endswith("32") else 1e-12)
        for k in ("physical","naive"):
            print(k,"final gaps",*[r["gaps"][-1][k] for r in chosen])
        times([r["samples"] for r in chosen],18,48)

    controls = {}
    for arm in ("trial","ordered"):
        rows = [read(f"{arm}-{s}") for s in SEEDS[:3]]
        print(arm)
        times([r["records"] for r in rows],12,24)
        print("median conversion seconds",median(r["conversion_s"] for r in rows))
        for s,r in zip(SEEDS,rows):
            ref = refs["budget-50",s]
            assert r["seed"]==s and r["source"]==ref["sha256"] and r["tokenizer"]==ref["tokenizer"]
            assert r["revision"]==census["revision"]
            assert r["removed"]==sum(v["width"] for v in ref["layers"].values())
            assert r["params"]["physical"]==ref["params"] and r["params"]["dense"]==12583166
            cost = sum(v["width"]*(1920 if ".mlp." in name else 768)
                       for name,v in ref["layers"].items())
            assert r["params"]["logical"]-ref["params"]==cost
            assert [v["step"] for v in r["errors"]]==[0,1,4,8,16,24]
            assert all(math.isfinite(v["gap"]) and 0<=v["changed"]<=256 for v in r["errors"])
            assert r["errors"][0]["gap"]<1e-5
            key = (r["windows"],r["corpus"],r["records"]["logical"]["loss"])
            assert key==controls.setdefault(s,key)
            print(s,"gaps",*[round(x["gap"],10) for x in r["errors"]],
                  "top-1 disagreements",r["errors"][-1]["changed"])
        print("peak gaps",max(v["gap"] for r in rows for v in r["errors"]))


if __name__=="__main__":
    main()
