"""Check Qwen3 benchmark records and summarize matched per-seed changes."""
import argparse
import json
import math
from pathlib import Path
from statistics import mean,median,stdev


ROOT = Path(__file__).resolve().parents[1]/"results"
SEEDS = (104,127,150,173,196,219)
PREVIOUS = "821aee3ea96ce530dffd0fd2e5145eafc2f7f3ea"


def read(name):
    return json.loads((ROOT/f"internal-{name}.json").read_text())


def archive(folder):
    raw = json.loads((folder/"qwen-cache-repeat-instruct.json").read_text())
    data = json.loads((folder/"qwen-repeat-instruct.json").read_text())
    runs = data["runs"]
    rows = [{k:r[k] for k in ("mode","seed","params","step","valid","test","last","train_s")}
            for r in runs if r["mode"] in ("fixed","pairs")]
    data = dict(commit=PREVIOUS,cache=data["cache"],tag=raw["tag"],
                model=raw["model"]["digest"],rows=rows,
                splits={k:raw[k] for k in ("train","valid","test")})
    (ROOT/"internal-reference.json").write_text(json.dumps(data,indent=2)+"\n")


def report(seeds):
    ref = read("reference")
    current = read("cache")
    assert ref["commit"]==PREVIOUS and current["version"]=="0.3.38"
    assert current["tag"]==ref["tag"] and current["model"]==ref["model"]
    for split,n in (("train",8181),("valid",2164),("test",2848)):
        row,baseline = current["splits"][split],ref["splits"][split]
        assert row["tokens"]==baseline["tokens"]==n
        assert row["token_hash"]==baseline["token_hash"] and row["nll"]==baseline["nll"]
    for split,row in read("baseline").items():
        assert math.isclose(row["native_ppl"],math.exp(current["splits"][split]["nll"]))
        assert abs(current["splits"][split]["nll"]-row["nll"])<.005
        assert math.isclose(row["ppl"],math.exp(row["nll"]))
        print(split,"base",row)
    previous = {}
    for mode in ("fixed","pairs"):
        selected = [r for r in ref["rows"] if r["mode"]==mode]
        assert tuple(r["seed"] for r in selected)==SEEDS
        runs = [r for r in selected if r["seed"] in seeds]
        assert all(r["params"]==45312 for r in runs)
        previous[mode] = [math.exp(r["test"]) for r in runs]
        print("prior",mode,"valid",mean(math.exp(r["valid"]) for r in runs),
              "test",mean(previous[mode]),"end",mean(math.exp(r["last"]) for r in runs))
    partial = read("restricted")
    assert partial["cache"]==ref["cache"]
    limited = {}
    for k in (2,4):
        runs = [r for r in partial["runs"] if r["rank"]==k and r["seed"] in seeds]
        assert tuple(r["seed"] for r in runs)==seeds
        for r in runs:
            assert r["params"]==k*(9728+2560)+2560
            assert [q[0] for q in r["trace"]]==list(range(8,81,8))
            step,best = min(r["trace"],key=lambda q:q[1])
            assert r["step"]==step and math.isclose(r["valid_ppl"],math.exp(best))
            assert r["elapsed"]>0 and r["test_ppl"]>1
        limited[k] = [r["test_ppl"] for r in runs]
        print("restricted rank",k,"valid test end",*[round(mean(r[key] for r in runs),5)
              for key in ("valid_ppl","test_ppl","last_ppl")],"updates",*[r["step"] for r in runs])
        print("test by seed",*[round(v,4) for v in limited[k]],"median train+validation",median(r["elapsed"] for r in runs))
        print("lower than prior fixed",sum(x<y for x,y in zip(limited[k],previous["fixed"])))
    framed = read("path")
    assert tuple(r["seed"] for r in framed)==SEEDS
    for r in framed:
        fixed = next(s for s in partial["runs"] if s["seed"]==r["seed"] and s["rank"]==4)
        assert r["trace"]==fixed["trace"] and r["scores"]["base"]==fixed["last_ppl"]
        assert [e["step"] for e in r["events"]]==[16,32,48,64]
        prior = [1.]*4
        for e in r["events"]:
            assert e["previous"]==prior
            assert len(e["path"])==4 and all(math.log2(v).is_integer() for v in e["path"])
            prior = e["path"]
    events = [e for r in framed for e in r["events"]]
    print("all six seeds, path moves",sum(e["path"]!=e["previous"] for e in events),
          "different choices",sum(e["path"]!=e["current"] for e in events))
    print("step 80 mean PPL",{k:mean(r["scores"][k] for r in framed)
                              for k in ("base","uniform","current","path")})
    scores = {}
    for mode in ("fixed","pairs","small"):
        rows = [read(f"{mode}-{s}") for s in seeds]
        for r,s in zip(rows,seeds):
            assert r["seed"]==s and r["mode"]==mode
            assert r["rank"]==(2 if mode=="small" else 4)
            assert r["params"]==r["rank"]*(9728+2560)+2560
            assert [q[0] for q in r["trace"]]==list(range(8,81,8))
            step,best = min(r["trace"],key=lambda q:q[1])
            assert r["step"]==step and math.isclose(r["valid_ppl"],math.exp(best))
            assert r["elapsed"]>=r["train_s"]>0 and r["test_ppl"]>1
            if step==80:
                assert math.isclose(r["last_ppl"],r["test_ppl"])
            if mode=="pairs":
                assert r["trace"][:2]==read(f"fixed-{s}")["trace"][:2]
            assert [e["step"] for e in r["events"]]==(list(range(20,81,4)) if mode=="pairs" else [])
            assert all(0<=e["rotated"]<=2 and e["change"]<1e-5 for e in r["events"])
        scores[mode] = [r["test_ppl"] for r in rows]
        print(mode,rows[0]["params"],"valid test end",*[round(mean(r[k] for r in rows),5)
              for k in ("valid_ppl","test_ppl","last_ppl")],"updates",*[r["step"] for r in rows])
        print("test by seed",*[round(v,4) for v in scores[mode]])
        print("time median train and total",median(r["train_s"] for r in rows),median(r["elapsed"] for r in rows))
        if mode=="pairs":
            events = [e for r in rows for e in r["events"]]
            print("rotations",sum(e["rotated"] for e in events),"max change",max(e["change"] for e in events))
        for label,b in (("prior fixed",previous["fixed"]),("internal fixed",scores["fixed"]),
                       ("same-rank restricted",limited[rows[0]["rank"]])):
            diff = [x-y for x,y in zip(scores[mode],b)]
            print(label,"percent change",100*mean(diff)/mean(b),"paired SD",stdev(diff),
                  "lower",sum(v<0 for v in diff))
    live = read("live-fixed-104")
    ref = read("fixed-104")
    assert live["step"]==ref["step"] and live["mode"]==ref["mode"] and live["seed"]==ref["seed"]
    for split in ("valid","test"):
        row = live[split]
        assert row["tokens"]==current["splits"][split]["tokens"]
        assert abs(row["delta_nll"])<.005 and row["changed"]>0
        assert abs(math.log(row["ppl"]/ref[split+"_ppl"])-row["delta_nll"])<1e-10
    print("native verification",live)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--archive",type=Path)
    cli.add_argument("--count",type=int,choices=range(2,7),default=6)
    args = cli.parse_args()
    if args.archive:
        archive(args.archive)
    else:
        report(SEEDS[:args.count])
