"""Replay on-disk trajectories and compare matched language modeling results."""
from pathlib import Path
from statistics import mean,median
import json


ROOT = Path(__file__).resolve().parents[1]/"results"
PILOT = (35,58,81)
REPEAT = (104,127,150)
FRESH = (173,196,219)
FIXED = ("balanced","rms","diagonal","metric","axes","random")


def get(key):
    return json.loads((ROOT/(key+".json")).read_text())


def same_stream(row,base):
    assert row["revision"]==base["revision"] and row["corpus"]==base["corpus"]
    assert row["seed"]==base["seed"]
    assert row["train"]["windows"]==(base["train"]["windows"] if "train" in base else base["windows"])


def show(title,rows):
    scores = [r["final"] for r in rows]
    assert len({r["params"] for r in scores})==1
    print(f"{title:22} {scores[0]['params']:8}  {mean(r['valid'] for r in scores):.6f}  "
          f"{mean(r['test'] for r in scores):.6f}  ",
          " ".join(f"{r['test']:.5f}" for r in scores))


def compare(rows,reference):
    pairs = [(r["final"]["test"],t["final"]["test"]) for r,t in zip(rows,reference)]
    delta = 100*(mean(v for v,_ in pairs)/mean(t for _,t in pairs)-1)
    return round(delta,4),sum(v<t for v,t in pairs),len(pairs)


def compare_group(seeds,prior,cut=900,pct=50,methods=FIXED):
    print("\ncut",cut,"budget",pct,"seeds",seeds)
    def rows(mode):
        return [get(f"coords-{mode}-{cut}-{pct}-{s}") for s in seeds]
    dense = [get(f"challenge-dense-{s}" if cut==900 else f"challenge-dense-300-{s}") if s in FRESH else
             prior[("dense-" if cut==900 else "dense-300-")+str(s)] for s in seeds]
    auto = rows("auto")
    balanced = rows("balanced") if cut==900 or seeds==FRESH else [prior[f"balanced-300-{s}"] for s in seeds]
    show("dense",dense)
    show("balanced",balanced)
    show("auto",auto)
    print("selected",*[r["report"]["chosen"] for r in auto])
    print("auto vs balanced, dense (percent, wins, n)",compare(auto,balanced),compare(auto,dense))
    for s,d,b,a in zip(seeds,dense,balanced,auto):
        same_stream(a,d)
        same_stream(a,b)
        if cut==300:
            for ref in (b,d):
                expected = ref["middle_train"]["windows"] if "middle_train" in ref else ref["middle_windows"]
                assert a["middle_train"]["windows"]==expected
        initial = get(f"initial-{cut}-{pct}-{s}")
        assert a["rank_map"]==b.get("rank_map",b.get("ranks"))==initial["fit"]["ranks"]
        assert len(a["rank_map"])==24 and a["relative"]<1e-5
        assert all(a[k]==initial[k] for k in ("seed","cut","percent","corpus","revision"))
        assert len(set(a["hashes"]))==4
        report = a["report"]
        assert report["chosen"]==min(FIXED,key=lambda k:sum(report["scores"][k]))
        assert report["gradients"]==12 and report["trial_steps"]==60 and report["score_batches"]==48
        if s in PILOT and cut==900:
            old = prior[("balanced-" if pct==50 else "balancedquarter-")+str(s)]
            assert b["final"]["test"]==old["final"]["test"] and b["rank_map"]==old["ranks"]
            assert d["final"]["test"]==get(f"scratch-dense-{s}")["final"]["test"]
    if methods:
        full = {}
        for k in methods:
            r = full[k] = rows(k)
            for a,x in zip(auto,r):
                same_stream(x,a)
                assert x["relative"]<1e-5 and x["report"]["chosen"]==k
                assert all(a[key]==x[key] for key in ("rank_map","initial_sha256"))
                if k==a["report"]["chosen"]:
                    assert x["train"]==a["train"] and x["final"]==a["final"]
            if k!="balanced":
                show(k,r)
        if len(methods)==len(FIXED):
            for j,s in enumerate(seeds):
                print("best test after the fact",s,min(methods,key=lambda k:full[k][j]["final"]["test"]))
    print("median fit and selection seconds",
          round(median(r["report"]["calibration_s"] for r in auto),3),
          round(median(r["report"]["search_s"] for r in auto),3))
    return dense,auto


def main():
    prior = get("previous")["rows"]
    for seeds in (PILOT,REPEAT,PILOT+REPEAT):
        dense,auto = compare_group(seeds,prior)
    for method in FIXED:
        print(method,"mean sensitivity, score, test",
              round(mean(r["report"]["sensitivity"][method] for r in auto),6),
              round(mean(mean(r["report"]["scores"][method]) for r in auto),6),
              round(mean(get(f"coords-{method}-900-50-{s}")["final"]["test"] for s in PILOT+REPEAT),6))
    for seeds in (PILOT,REPEAT,PILOT+REPEAT):
        compare_group(seeds,prior,pct=25,methods=())
    compare_group(PILOT+REPEAT,prior,cut=300,methods=())
    compare_group(FRESH,prior,cut=300,methods=())
    for cut in (300,900):
        d,b,a = [],[],[]
        for s in PILOT+REPEAT+FRESH:
            tag = ("-300-" if cut==300 else "-")+str(s)
            d.append(get("challenge-dense"+tag) if s in FRESH else prior["dense"+tag])
            b.append(get(f"coords-balanced-{cut}-50-{s}") if s in FRESH or cut==900 else prior["balanced"+tag])
            a.append(get(f"coords-auto-{cut}-50-{s}"))
        print("All nine half-budget seeds, cut",cut)
        show("dense",d)
        show("balanced",b)
        show("auto",a)
        print("vs balancing, dense",compare(a,b),compare(a,d))
    dense,auto = compare_group(FRESH,prior,methods=("axes",))
    extra = [get(f"challenge-long-{s}") for s in FRESH]
    show("balanced 360 updates",extra)
    print("auto vs longer training",compare(auto,extra))
    for steps in (348,360):
        runs = [get(f"extra-{steps}-{s}") for s in FRESH]
        for row,a,l in zip(runs,auto,extra):
            assert row["calibration"]==a["hashes"][0]
            assert row["report"]["chosen"]=="axes" and row["report"]["trial_steps"]==0
            assert row["report"]["gradients"]==12
            if steps==360:
                same_stream(row,l)
        show("direct axes "+str(steps),runs)
        print("vs 360 balanced",compare(runs,extra))
    show("previous unbalanced",[prior[f"fisher-{s}"] for s in PILOT])
    show("previous quarter",[prior[f"quarter-{s}"] for s in PILOT])
    for seeds in (PILOT,FRESH,PILOT+FRESH):
        print("from scratch seeds",seeds)
        dense = [get(f"scratch-dense-{s}" if s in PILOT else f"challenge-dense-{s}") for s in seeds]
        small = [get(f"scratch-quarter-{s}") for s in seeds]
        for s,d,q in zip(seeds,dense,small):
            same_stream(q,d)
            p = d if s in PILOT else get(f"prefix-{s}")
            assert p["prefix"]["windows"]==q["prefix"]["windows"]
            assert q["config"]==p["config"]
        show("dense",dense)
        show("scratch quarter",small)
        print("scratch vs dense",compare(small,dense))
        for mode in ("half","half-iid"):
            others = [get(f"scratch-{mode}-{s}") for s in seeds]
            for x,y in zip(others,small):
                same_stream(x,y)
                assert x["prefix"]["windows"]==y["prefix"]["windows"] and x["config"]==y["config"]
            show("scratch "+mode,others)
            print(mode,"vs dense",compare(others,dense))
    for key in ("direct","search","default"):
        print("setup seconds",key,median(r[key]["elapsed"] for r in get("cost")))
    for kind in ("forward","step"):
        ext = get("extended")
        for method in ext[0]["ms"][kind]:
            print(kind,method,round(median(median(r["ms"][kind][method]) for r in ext),4))
    data = [json.loads(p.read_text()) for p in ROOT.glob("coords-*.json")]
    audit = get("unchanged")
    assert len(audit)==24
    decisions = []
    for key,row in audit.items():
        initial = get("coords-auto-"+key)
        assert row["hashes"]==initial["hashes"][:3]
        scores = {"original":row["scores"],**initial["report"]["scores"]}
        decisions.append(min(scores,key=lambda k:sum(scores[k])))
    print("seven-way choices",{k:decisions.count(k) for k in sorted(set(decisions))})
    print("max relative logit change",max(r["relative"] for r in data))
    print("records",len(data),"unique continuations",sum("reuse" not in r for r in data))


if __name__=="__main__":
    main()
