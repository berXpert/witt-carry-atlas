"""Replay the two-layer adaptation study with only standard Python and saved records."""
import argparse
from hashlib import sha256
import json
import math
from pathlib import Path
from statistics import median,mean
import struct


SEEDS = (35,58,81)
ROOT = Path(__file__).resolve().parents[1]/"results"
PARENT = "821aee3ea96ce530dffd0fd2e5145eafc2f7f3ea"
SCALES = {"quarter":.25,"half":.5,"split":1.,"twice":2.,"four":4.}


def read(name):
    return json.loads((ROOT/("stack-"+name+".json")).read_text())


def archive(path):
    def previous(name):
        return json.loads((path/("gpt2-"+name+".json")).read_text())
    source = previous("cache")
    assert source["params"]==124439808
    out = dict(commit=PARENT,cache=source,frozen=previous("frozen"))
    for step,prefix in ((1,""),(3,"rate-")):
        for mode in ("dense","svd","svd-pairs"):
            group = []
            for seed in SEEDS:
                r = previous(f"{prefix}{mode}-{seed}")
                assert all(r[k]==source[k] for k in ("corpus","revision"))
                assert r["steps"]==100 and r["batch"]==4 and r["seed"]==seed
                assert r["lr"]==step/10000
                group.append({k:r[k] for k in ("seed","windows","trainable","final","train_s")})
            out[f"{step}-{mode}"] = group
    (ROOT/"stack-controls.json").write_text(json.dumps(out,indent=2)+"\n")


def validate_score(row):
    for key in ("valid","test"):
        result = row[key]
        assert result["targets"]==2048
        assert math.isclose(math.exp(result["nll"]),result["ppl"])


def score(name,runs):
    print(name,"trainable",runs[0]["trainable"],
          "valid / test",*(round(mean(r["final"][k]["ppl"] for r in runs),4) for k in ("valid","test")),
          "tests",*[round(r["final"]["test"]["ppl"],4) for r in runs],
          "median seconds",round(median(r["train_s"] for r in runs),3))


def check_pilot(row,windows,seed,step):
    assert row["seed"]==seed and row["windows"]==windows and row["lr"]==step/10000
    assert len(row["train"])==400 and len(row["support"])==8 and len(row["probe"])==8
    assert all(len(h)==4 for h in row["support"])
    ids = row["train"]+sum(row["support"],[])+row["probe"]
    assert len(set(ids))==440 and min(ids)>=0 and max(ids)<512
    assert sha256(struct.pack("<400q",*row["train"])).hexdigest()==windows
    assert [r["scale"] for r in row["table"]]==list(SCALES.values())
    assert all(len(r["kl"])==3 and all(0<=k<100 for k in r["kl"]) for r in row["table"])
    assert min(row["table"],key=lambda x:sum(x["kl"]))["scale"]==row["scale"]==SCALES[row["mode"]]


def main():
    previous,c = read("controls"),read("cache")
    assert previous["commit"]==PARENT
    for k in ("revision","files","corpus","context","scored"):
        assert previous["cache"][k]==c[k]
    assert c["context"]==64 and c["scored"]==16
    for split,n in (("train",512),("valid",128),("test",128)):
        assert previous["cache"]["splits"][split]["examples_sha256"]==c["splits"][split]["examples_sha256"]
        assert c["splits"][split]["rows"]==n
    validate_score(previous["frozen"])
    print("frozen",previous["frozen"]["test"]["ppl"],"cache s",sum(x["seconds"] for x in c["splits"].values()))
    for step in (1,3):
        print("peak lr",step/10000)
        old = previous[f"{step}-svd"]
        for mode in ("dense","svd","svd-pairs"):
            runs = previous[f"{step}-{mode}"]
            for r,s in zip(runs,old):
                assert r["windows"]==s["windows"] and r["seed"]==s["seed"]
                validate_score(r["final"])
            score("prior-"+mode,runs)
        pilot = [read(f"pilot-{step}-{s}") for s in SEEDS]
        for p,base in zip(pilot,old):
            check_pilot(p,base["windows"],base["seed"],step)
        outputs = {}
        for mode in ("dense","last","first","split","pairs","quarter","half","twice","four"):
            rows = [read(f"{step}-{mode}-{s}") for s in SEEDS]
            for s,r,control in zip(SEEDS,rows,old):
                assert r["seed"]==control["seed"]==s and r["mode"]==mode
                assert r["lr"]==step/10000 and r["windows"]==control["windows"]
                assert all(r[k]==c[k] for k in ("revision","corpus"))
                assert r["trainable"]==(4719360 if mode=="dense" else 246528)
                assert r["steps"]==len(r["losses"])==len(r["times"])==100 and r["batch"]==4
                assert all(0<x<math.inf for x in r["losses"]+r["times"])
                assert max(r["merged_relative"],r["initial_relative"])<1e-5
                assert [e["step"] for e in r["events"]]==(list(range(5,101,5)) if mode=="pairs" else [])
                validate_score(r["final"])
                if mode=="last":
                    assert all(abs(r["final"][k]["nll"]-control["final"][k]["nll"])<1e-5
                               for k in ("valid","test"))
                r["train_s"] = sum(r["times"])
            score(mode,rows)
            outputs[mode] = rows
        print("pilot scales",[p["scale"] for p in pilot],
              "median s",median(p["seconds"] for p in pilot))
        chosen = [outputs[p["mode"]][i] for i,p in enumerate(pilot)]
        score("pilot choice",chosen)
        # Training-loss gap is a longer-horizon diagnostic, not a distributional distance.
        for name,runs in [("pilot",chosen)]+[(m,outputs[m]) for m in SCALES]:
            gaps = [mean(abs(a-b) for a,b in zip(run["losses"][8:],dense["losses"][8:]))
                    for run,dense in zip(runs,outputs["dense"])]
            print(name,"matched CE gap",round(mean(gaps),6))
        print("median setup",median(r["setup_s"] for r in outputs["split"]))
        print("median step ms",[(m,round(1000*median(median(r["times"]) for r in outputs[m]),2))
                                 for m in ("dense","last","split","pairs")])
    smoke = read("native")
    assert smoke["trainable"]==30720 and smoke["steps"]==8
    assert max(smoke["initial"],smoke["merged"])<1e-5<smoke["change"]
    print("native",smoke)
    for mode,run in read("timing").items():
        assert len(run["times_ms"])==20 and len(run["losses"])==25
        original = read("3-"+mode+"-35")["losses"][:25]
        assert max(abs(a-b) for a,b in zip(original,run["losses"]))<1e-5
        print("interleaved",mode,"median, mean",median(run["times_ms"]),mean(run["times_ms"]))
    v = read("verify")
    assert max(v["gradients"].values())<1e-4
    for k in ("valid","test"):
        assert v[k]["max_logit"]<1e-3 and v[k]["delta"]<1e-5
        ref = read("3-split-35")["final"][k]["nll"]
        assert math.isclose(abs(v[k]["nll"]-ref),v[k]["delta"])
    print("full-model checks",v)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--archive",type=Path)
    args = cli.parse_args()
    if args.archive:
        archive(args.archive)
    else:
        main()
