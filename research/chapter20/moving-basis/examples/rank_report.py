"""Recheck parameter accounting, data hashes, controlled baselines and edit costs."""
import argparse
import json
from pathlib import Path
from statistics import mean,median


ROOT = Path(__file__).resolve().parents[1]/"results"
PRIMARY = (35,58,81)
FOLLOW = (173,196,219)
PREVIOUS = "9462e89357bac074861a53244c4ba45698bc9405"


def read(path):
    return json.loads(path.read_text())


def archive(folder):
    earlier = read(folder/"previous.json")["rows"]
    rows = {}
    for seed in PRIMARY+FOLLOW:
        base = read(folder/f"coords-auto-300-50-{seed}.json")
        assert base["report"]["chosen"]=="axes"
        if seed in PRIMARY:
            dense = earlier[f"dense-300-{seed}"]
            old = earlier[f"balanced-300-{seed}"]
        else:
            dense = read(folder/f"challenge-dense-300-{seed}.json")
            old = read(folder/f"coords-balanced-300-50-{seed}.json")
        row = {key:base[key] for key in ("seed","cut","percent","corpus","revision","rank_map","initial_sha256")}
        row["middle"] = base["middle_train"]["windows"]
        row["train"] = base["train"]["windows"]
        for x in dense,old:
            assert x["seed"]==seed and x["corpus"]==row["corpus"] and x["revision"]==row["revision"]
            assert x["cut"]==300
            if seed in PRIMARY:
                assert (x["middle_windows"],x["windows"])==(row["middle"],row["train"])
            else:
                assert x["middle_train"]["windows"]==row["middle"] and x["train"]["windows"]==row["train"]
        row["dense"],row["balanced"],row["axes"] = dense["final"],old["final"],base["final"]
        rows[seed] = row
    (ROOT/"rank-history.json").write_text(json.dumps(dict(source=PREVIOUS,rows=rows),indent=2)+"\n")


def cost(n):
    return 384 if ".attn." in n else 960


def weight(ranks):
    return sum(cost(n)*r for n,r in ranks.items())


def check(row,prior):
    assert row["seed"]==prior["seed"]
    assert all(row[k]==prior[k] for k in ("revision","corpus","initial_sha256"))
    assert row["initial_ranks"]==prior["rank_map"]
    assert row["middle_train"]["windows"]==prior["middle"]
    assert row["train"]["windows"]==prior["train"]
    assert len(row["middle_train"]["trace"])==6 and len(row["train"]["trace"])==3
    assert row["axes_report"]["chosen"]=="axes"
    assert prior["axes"]["params"]==934018
    released = 0
    assert [event["step"] for event in row["records"]]==[400,500,600,700,800,1000,1100]
    preserved = dict(row["initial_ranks"])
    for event in row["records"]:
        edit = event["update"]
        assert edit["relative_error"]<=row["tolerance"]
        assert edit["before"]==preserved
        scalars = 0
        assert edit["relative_error"]>=0 and event["check"]>=0
        assert 0<len(edit["moves"])<=2
        accepts = [(n,q,k) for n,q,k,e in edit["attempts"] if e is not None and e<=row["tolerance"]]
        assert accepts==[tuple(move[:3]) for move in edit["moves"]]
        for n,q,k,c in edit["moves"]:
            assert 1<=k<=row["cap"]
            assert cost(n)==c
            if q is not None:
                assert cost(q)==c
            assert (q is None)==(row["policy"]=="release")
            assert (n==q)==(row["policy"]=="local")
            preserved[n] -= k
            if q is not None:
                preserved[q] += k
                scalars += k*c
            else:
                released += k*c
        assert preserved==edit["after"]
        assert min(preserved.values())>=8 and max(preserved.values())<=192
        assert scalars==edit["recycled_scalars"]
        assert weight(preserved)+released==weight(prior["rank_map"])
        assert weight(edit["before"])-weight(edit["after"])==edit.get("released_scalars",0)
        if row["policy"]=="coupled":
            assert "basis" in event and event["basis"]["step"]==100
    assert row["ranks"]==preserved
    assert row["final"]["params"]==934018-released
    if row["policy"]=="local":
        assert row["ranks"]==row["initial_ranks"]


def line(label,rows):
    print(label,round(mean(r["valid"] for r in rows),6),round(mean(r["test"] for r in rows),6),
          "tests",*[round(r["test"],6) for r in rows])


def report():
    header = read(ROOT/"rank-history.json")
    assert header["source"]==PREVIOUS
    old = header["rows"]
    for seeds in (PRIMARY,FOLLOW):
        profiles = {}
        for mode in ("transfer","local","random","coupled","release"):
            cap = 24 if mode=="release" else 8
            paths = [ROOT/f"rank-{mode}-{cap}-{s}.json" for s in seeds]
            if not all(p.exists() for p in paths):
                if seeds==PRIMARY:
                    raise FileNotFoundError(next(p for p in paths if not p.exists()))
                continue
            profiles[mode] = [read(p) for p in paths]
            assert all(r["policy"]==mode and r["cap"]==cap and r["tolerance"]==.02 for r in profiles[mode])
        if not profiles:
            continue
        print("seed set",seeds)
        for key in ("dense","balanced","axes"):
            line(key,[old[str(s)][key] for s in seeds])
        if seeds==PRIMARY:
            baseline = [ROOT/f"move-drift-{s}.json" for s in seeds]
            if all(p.exists() for p in baseline):
                drift = [read(p) for p in baseline]
                for s,d in zip(seeds,drift):
                    assert d["initial_sha256"]==old[str(s)]["initial_sha256"]
                    assert d["middle_train"]["windows"]==old[str(s)]["middle"]
                    assert d["train"]["windows"]==old[str(s)]["train"]
                line("drift",[r["final"] for r in drift])
        for mode,rows in profiles.items():
            for s,r in zip(seeds,rows):
                check(r,old[str(s)])
            line(mode,[r["final"] for r in rows])
            paired = [r["final"]["test"]-old[str(s)]["axes"]["test"] for s,r in zip(seeds,rows)]
            print("test minus axes",*[round(x,6) for x in paired])
            print("median batch 16 ms",round(median(r["final"]["batch16_ms"] for r in rows),3),
                  "median train sec",round(median(r["middle_train"]["seconds"]+r["train"]["seconds"] for r in rows),2))
            edits = [e for r in rows for e in r["records"]]
            gross = [sum(e["update"]["recycled_scalars"] for e in r["records"]) for r in rows]
            net = [sum(max(0,k-r["initial_ranks"][n])*cost(n) for n,k in r["ranks"].items()) for r in rows]
            elapsed = [sum(e["seconds"] for e in r["records"]) for r in rows]
            print("gross",gross,"net",net,"events",len(edits),
                  "attempts",sum(len(e["update"]["attempts"]) for e in edits))
            print("worst guard",max(e["update"]["relative_error"] for e in edits),
                  "check",max(e["check"] for e in edits),"median edit sec",round(median(elapsed),4))
            if mode=="transfer":
                print("first block feedforward receipts",
                      [sum(".0.mlp." in q for e in r["records"] for _,q,_,_ in e["update"]["moves"])
                       for r in rows])
            if mode=="release":
                print("final counts",*[r["final"]["params"] for r in rows])
                print("budget reductions %",*[round(100*(1-r["final"]["params"]/934018),3) for r in rows])
            if mode=="coupled":
                print("rotated",sum(len(e["basis"]["changed"]) for e in edits),"of",len(edits)*24)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--archive",type=Path)
    args = cli.parse_args()
    if args.archive:
        archive(args.archive)
    else:
        report()
