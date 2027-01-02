"""Replay the native comparison with standard Python. --resolve adds byte DP."""
import argparse
import json
import math
from pathlib import Path
from statistics import mean,median

ROOT = Path(__file__).resolve().parents[1]/"results"
SEEDS = (35,58,81,104,127,150)
MODES = ("88","84","48","44")


def read(key,s):
    return json.loads((ROOT/f"native-{key}-{s}.json").read_text())


def metric(a):
    for split,t,b in (("valid",24448,55647),("test",24832,55600)):
        v = a[split]
        assert v["tokens"]==t and v["bytes"]==b
        assert math.isclose(math.exp(v["nats"]/t),v["ppl"])
        assert math.isclose(v["nats"]/math.log(2)/b,v["bpb"])


def check_plan(row,resolve):
    p = row["plan"]
    costs = p["cost_per_bit"]
    bias = p["overhead"]
    errors = {k:{int(bits):loss for bits,loss in e.items()} for k,e in p["errors"].items()}
    assert set(errors)==set(costs)==set(p["choices"])==set(bias) and len(errors)==36
    assert p["budget"]==sum(bias.values())+6*sum(costs.values())
    assert all(v in (4,8) for v in p["choices"].values())
    total = sum(bias[k]+costs[k]*b for k,b in p["choices"].items())
    assert total==p["packed_bytes"]<=p["budget"]
    assert math.isclose(sum(errors[k][b] for k,b in p["choices"].items()),p["loss"])
    if resolve:
        from wittpath import allocate_blocks
        plan = allocate_blocks(errors,costs,dict.fromkeys(costs,0),p["budget"],biases=bias)
        assert plan.ranks==p["choices"]
        assert plan.parameters==total and math.isclose(plan.loss,p["loss"])
    return p


def accuracy(seeds,mixed,resolve):
    sources = [read("source",s) for s in seeds]
    scores = {mode:[] for mode in ("dense","fixed","simulated",*MODES)}
    if mixed:
        scores["mixed"] = []
    for s,ref in zip(seeds,sources):
        assert ref["seed"]==s and ref["commit"]=="aa396c731b9ae3a7704b0b1c98fc0150144cd70d"
        assert ref["revision"]=="92d63d4e8bb4df75c3b71618f31ddde2378b2bcd"
        assert ref["source"]=="86c4e6aa9db7c042ec79f339dcb96d42b0075e16b8fc2e86bf0ca57e2dc565ed"
        assert ref["tokenizer"]==sources[0]["tokenizer"]
        if s==35:
            for split in ("valid","test"):
                assert ref["reload"][split]==ref["fixed"][split]
        other = (ref["fixed"]["params"]-ref["projection_params"])*4
        for key in ("dense","fixed","simulated"):
            scores[key].append((ref[key],ref[key]["params"]*4))
        p = None
        if mixed:
            row = read("mixed",s)
            assert row["seed"]==s and row["backend"]=="arm64-dotprod"
            p = check_plan(row,resolve)
            scores["mixed"].append((row["metrics"],other+p["packed_bytes"]))
            print("mixed",s,"W8 layers",sum(v==8 for v in p["choices"].values()),
                  "of 36, spend",p["packed_bytes"],"/",p["budget"])
        for mode in MODES:
            r = read(mode,s)
            assert r["seed"]==s and r["mode"]==mode and r["backend"]=="arm64-dotprod"
            assert r["other_coefficient_bytes"]==other and r["elapsed_s"]>0
            if p:
                assert r["packed_bytes"]==sum(p["overhead"].values())+int(mode[0])*sum(p["cost_per_bit"].values())
            scores[mode].append((r["metrics"],other+r["packed_bytes"]))
    print("means over seeds",seeds,"mode / model coefficient bytes / valid PPL / test PPL / test bpb / test by seed")
    for mode,items in scores.items():
        for r,_ in items:
            metric(r)
        print(mode,round(mean(b for r,b in items)),*(round(mean(r[split][k] for r,b in items),6)
              for split,k in (("valid","ppl"),("test","ppl"),("test","bpb"))),
              [round(r["test"]["ppl"],4) for r,b in items])
    for mode in MODES:
        rows = [read(mode,s) for s in seeds]
        print(mode,"mean projection bytes",round(mean(r["packed_bytes"] for r in rows)),
              "median setup ms",round(1000*median(r["setup_s"] for r in rows),4))
    if mixed:
        print("mixed median ms",round(1000*median(read("mixed",s)["fit_s"] for s in seeds),4))


def speed(seeds):
    rows = [read("speed",s) for s in seeds]
    modes = ("dense","compact",*MODES,"mixed")
    for s,r in zip(seeds,rows):
        assert r["model"]==read("source",s)["checkpoint"] and r["seed"]==s
        assert r["backend"]=="arm64-dotprod"
        for k,n in (("token_us",96),("prefill_us",14),("prefill4_us",7)):
            assert set(r[k])==set(modes)
            for times in r[k].values():
                assert len(times)==n and all(math.isfinite(t) and t>0 for t in times)
        assert all(math.isfinite(q["relative"]) and 0<=q["changes"]<=96 for q in r["cache_checks"].values())
        for d in r["layer_us"].values():
            for length in ("1","127"):
                assert all(len(d[length][mode])==21 for mode in modes)
    print("timings, median of seed medians (microseconds), decode / one prompt / four prompts")
    for mode in modes:
        print(mode,*(round(median(median(r[k][mode]) for r in rows),2)
              for k in ("token_us","prefill_us","prefill4_us")),
              "decode by seed",[round(median(r["token_us"][mode]),1) for r in rows],
              "cached maximum gap",max(r["cache_checks"][mode]["relative"] for r in rows),
              "top-1 differences",sum(r["cache_checks"][mode]["changes"] for r in rows))
    for name,d in rows[0]["layer_us"].items():
        print("seed",seeds[0],name,d["shape"])
        for length in ("1","127"):
            print(length,*(round(median(d[length][m]),3) for m in modes))


if __name__=="__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--resolve",action="store_true")
    p.add_argument("--scores-only",action="store_true")
    p.add_argument("--uniform-only",action="store_true")
    p.add_argument("--seeds",type=int,nargs="+",default=SEEDS)
    args = p.parse_args()
    accuracy(args.seeds,not args.uniform_only,args.resolve)
    if not args.scores_only and not args.uniform_only:
        speed(args.seeds[:3])
