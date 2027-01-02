"""Recheck paired records and derive means with Python's standard library."""
import argparse
from hashlib import sha256
import json
import math
from pathlib import Path
from statistics import mean,median,stdev

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"results"
SEEDS = (35,58,81,104,127,150,173,196,219)
PRIOR = "9462e89357bac074861a53244c4ba45698bc9405"


def read(path):
    return json.loads(path.read_text())


def archive(source):
    old = read(source/"previous.json")
    records = {}
    for s in SEEDS:
        a = read(source/f"coords-auto-300-50-{s}.json")
        assert a["report"]["chosen"]=="axes"
        if s<=150:
            b,d = (old["rows"][f"{k}-300-{s}"] for k in ("balanced","dense"))
        else:
            b = read(source/f"coords-balanced-300-50-{s}.json")
            d = read(source/f"challenge-dense-300-{s}.json")
        assert b.get("ranks",b.get("rank_map"))==a["rank_map"]
        windows = [a[k]["windows"] for k in ("middle_train","train")]
        for r in (b,d):
            assert all(r[k]==a[k] for k in ("seed","revision","corpus","cut"))
            if "windows" in r:
                assert windows==[r["middle_windows"],r["windows"]]
            else:
                assert windows==[r[k]["windows"] for k in ("middle_train","train")]
        records[s] = dict(axes=a["final"],balanced=b["final"],dense=d["final"],ranks=a["rank_map"],
                          windows=windows,initial_sha256=a["initial_sha256"],revision=a["revision"],
                          corpus=a["corpus"])
    (OUT/"controls.json").write_text(json.dumps(dict(commit=PRIOR,earlier=old["commit"],rows=records),
                                              indent=2)+"\n")


def compare(mode,rows,base):
    test = [x["test"] for x in rows]
    diff = [x-y["test"] for x,y in zip(test,base)]
    print(f'{mode:10} {len(rows):2d}  {mean(x["valid"] for x in rows):.6f}  {mean(test):.6f}'
          f'  change {mean(diff):+.6f}  SD {stdev(diff):.6f}  lower {sum(v<0 for v in diff)}')


def character():
    source = read(OUT/"controls.json")
    assert source["commit"]==PRIOR
    print("Character task, n, validation, test, paired test change vs prior axes")
    for seeds,modes in ((SEEDS[:3],("fixed","drift","periodic","diagonal","reset")),
                        (SEEDS,("ema","pairs","joint"))):
        ref = [source["rows"][str(s)] for s in seeds]
        base = [r["axes"] for r in ref]
        for key in ("dense","balanced","axes"):
            compare(key,[r[key] for r in ref],base)
        for mode in modes:
            records = []
            events = []
            for s,c in zip(seeds,ref):
                r = read(OUT/f"move-{mode}-{s}.json")
                assert r["seed"]==s and r["mode"]==mode
                assert all(c[k]==r[k] for k in ("corpus","revision","ranks","initial_sha256"))
                assert [r[k]["windows"] for k in ("middle_train","train")]==c["windows"]
                assert c["dense"]["params"]==1819522
                assert c["axes"]["params"]==r["final"]["params"]==934018
                for stage,steps,start in (("middle_train",600,300),("train",300,0)):
                    interval = 25 if mode in ("ema","pairs","joint") else 100
                    expected = list(range(interval,steps,interval)) if mode!="fixed" else []
                    logs = r[stage]["events"]
                    assert [e["step"] for e in logs]==expected
                    for e in logs:
                        assert e["relative"]<1e-5 and e["actual_step"]==start+e["step"]
                        assert set(e["gain"])==set(c["ranks"]) and set(e["changed"])<=set(c["ranks"])
                        if mode=="drift":
                            assert set(e["changed"])=={k for k,v in e["gain"].items() if v>.04}
                    events.extend(logs)
                records.append(r["final"])
            compare(mode,records,base)
            if mode=="fixed":
                assert all(x[k]==y[k] for x,y in zip(base,records) for k in ("valid","test"))
            if events:
                print("    events",len(events),"changed",sum(len(e["changed"]) for e in events),
                      "rotated",sum(e.get("rotated",0) for e in events),
                      "peak history",max(e["history_bytes"] for e in events),
                      "max relative",format(max(e["relative"] for e in events),".3g"))
            if len(seeds)==9:
                compare(mode+" last",[r for r in records[-3:]],base[-3:])
                compare("vs dense",records,[r["dense"] for r in ref])


def timings():
    print("CPU character timing, median forward and mean step in ms")
    for mode,rows in read(OUT/"timing.json").items():
        assert len(rows)==2 and all(len(r["forward"])==20 for r in rows)
        steps = [s for r in rows for s in r.get("step",[])]
        assert len(steps)==(0 if mode=="release" else 200)
        print(mode,round(median(t for r in rows for t in r["forward"]),3),
              round(mean(steps),3) if steps else "inference only")


def qwen():
    for trial,seeds in (("",SEEDS[:3]),("repeat-",SEEDS[3:])):
        for model in ("instruct","thinking"):
            tag = trial+model
            data = read(OUT/f"qwen-cache-{tag}.json")
            rows = read(OUT/f"qwen-{tag}.json")["runs"]
            print(tag,len(seeds),"seeds",data["test"]["tokens"],"targets")
            print("frozen valid/test",*[round(math.exp(data[k]["nll"]),5) for k in ("valid","test")])
            axes = [x for x in rows if x["mode"]=="axes"]
            for mode in ("dense","fixed","axes","drift","pairs","ema"):
                runs = [x for x in rows if x["mode"]==mode]
                assert tuple(x["seed"] for x in runs)==seeds
                for r in runs:
                    assert (r["step"],r["valid"])==tuple(min(r["validation"],key=lambda t:t[1]))
                    assert r["params"]==(655616 if mode=="dense" else 45312)
                    assert all(e["max_abs"]<1e-4 for e in r["events"])
                    assert len(r["events"])==dict(pairs=16,ema=16,drift=4).get(mode,0)
                print(f"{mode:8}",*(round(mean(math.exp(r[k]) for r in runs),5)
                                    for k in ("valid","test","last")),
                      "lower vs axes",sum(x["test"]<y["test"] for x,y in zip(runs,axes)),
                      "steps",*[r["step"] for r in runs])


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--archive",type=Path,help="prior learn-coords/results directory")
    cli.add_argument("--only",choices=("character","qwen"))
    args = cli.parse_args()
    if args.archive:
        archive(args.archive)
    if args.only!="qwen":
        character()
        timings()
    if args.only!="character":
        qwen()
