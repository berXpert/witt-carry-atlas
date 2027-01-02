"""Recompute the block budget experiment and check its historical controls."""
import argparse
import json
import math
from pathlib import Path
from statistics import mean,median,stdev

SEEDS = (35,58,81,104,127,150)
ROOT = Path(__file__).resolve().parents[1]/"results"
PIN = "821aee3ea96ce530dffd0fd2e5145eafc2f7f3ea"


def read(path):
    return json.loads(path.read_text())


def archive(folder):
    rows = {}
    for s in SEEDS:
        student = read(folder/f"large-student-{s}.json")
        prefix = read(folder/f"large-prefix-{s}.json")
        dense,fixed,pairs,evolving = rows0 = [
            read(folder/f"large-{k}-{s}.json") for k in ("dense","fixed","pairs","evolving")]
        assert all(r["train"]["windows"]==dense["train"]["windows"] and r["seed"]==s
                   and all(r[k]==dense[k] for k in ("tokenizer","corpus","revision")) for r in rows0)
        assert fixed["initial_sha256"]==pairs["initial_sha256"]==evolving["initial_sha256"]
        assert prefix["cut"]==120 and prefix["total"]==360 and prefix["batch"]==4
        rows[s] = dict(initial_sha256=dense["initial_sha256"],tokenizer=dense["tokenizer"],
                       corpus=dense["corpus"],revision=dense["revision"],windows=dense["train"]["windows"],
                       budget=student["budget"],selected=student["fit"]["selected_parameters"],
                       ranks=student["ranks"],initial=student["initial"],dense=dense["final"],
                       fixed=fixed["final"],pairs=pairs["final"],evolving=evolving["final"])
    (ROOT/"budget-controls.json").write_text(json.dumps(dict(commit=PIN,rows=rows),indent=2)+"\n")



def check_plan(profile,plan,spend,minimum,lower,resolve):
    losses = {k:{int(r):v for r,v in opts.items()} for k,opts in profile["losses"].items()}
    groups = profile["groups"]
    keys = set(groups)
    assert keys==set(losses)==set(plan["ranks"])==set(profile["units"])==set(profile["biases"])
    per_block = dict.fromkeys(groups.values(),0)
    assert len(keys)==36 and set(per_block)==set("012345")
    for key,rank in plan["ranks"].items():
        assert set(losses[key])==set(range(16,385,16)) and rank>=lower.get(key,1)
        assert groups[key]==key.split(".")[2]
        unit = 1920 if ".mlp." in key else 768
        bias = 1536 if key.endswith(".c_fc") else 384
        assert profile["units"][key]==unit and profile["biases"][key]==bias
        per_block[groups[key]] += rank*unit+bias
    assert per_block==plan["per_block"] and min(per_block.values())>=minimum
    assert sum(per_block.values())==plan["parameters"]==spend
    assert math.isclose(plan["loss"],sum(losses[k][r] for k,r in plan["ranks"].items()))
    if resolve:
        from wittpath.budget import allocate_blocks
        new = allocate_blocks(losses,profile["units"],groups,spend,biases=profile["biases"],
                              minimum=dict.fromkeys(per_block,minimum),minimum_rank=lower,exact=True)
        assert vars(new)==plan
    return 100*(per_block["0"]+per_block["1"])/spend


def scores(name,rows,refs):
    for d in rows:
        for split,ntok,nbyte in (("valid",24448,55647),("test",24832,55600)):
            r = d[split]
            assert (r["tokens"],r["bytes"])==(ntok,nbyte)
            assert math.isclose(math.log(r["ppl"]),r["nats"]/ntok)
            assert math.isclose(r["bpb"],r["nats"]/nbyte/math.log(2))
    tests = [d["test"]["ppl"] for d in rows]
    print(name,"validation PPL, test PPL, test bits/byte",
          *(round(mean(d[split][metric] for d in rows),6) for split,metric in
            (("valid","ppl"),("test","ppl"),("test","bpb"))))
    print(" test",*[round(v,4) for v in tests])
    for other in ("dense","fixed"):
        base = [c[other]["test"]["ppl"] for c in refs]
        diff = [x-y for x,y in zip(tests,base)]
        print(" vs",other,"change %",round(100*mean(diff)/mean(base),4),
              "lower",sum(d<0 for d in diff),
              "paired mean and SD",round(mean(diff),5),
              round(stdev(diff),5) if len(diff)>1 else None)


def audit(seeds,resolve,primary):
    reference = read(ROOT/"budget-controls.json")
    assert reference["commit"]==PIN
    refs = [reference["rows"][str(s)] for s in seeds]
    profiles = [read(ROOT/f"budget-profile-{s}.json") for s in seeds]
    initial = []
    for s,c,p in zip(seeds,refs,profiles):
        assert p["seed"]==s and p["global_plan"]["ranks"]==c["ranks"]
        for key in ("revision","corpus","tokenizer","initial_sha256"):
            assert c[key]==p[key]
        assert c["selected"]<=c["budget"]==5308416 and c["dense"]["params"]==12583166
        assert c["fixed"]["params"]==12583166-2*c["budget"]+c["selected"]
        initial.append(check_plan(p,p["global_plan"],c["selected"],0,{},resolve))
    print("seeds",seeds)
    print("global first-two percent",*[round(v,4) for v in initial])
    print("median fit seconds",median(p["fit_s"] for p in profiles))
    print("global initial test",mean(c["initial"]["test"]["ppl"] for c in refs))
    for mode in ("dense","fixed","pairs","evolving"):
        scores(mode,[c[mode] for c in refs],refs)
    for mode in (("50","90") if primary else ("50","90","projection-50")):
        pct = int(mode.split("-")[-1])
        rows = [read(ROOT/f"budget-{mode}-{s}.json") for s in seeds]
        first = []
        for s,r,c,p in zip(seeds,rows,refs,profiles):
            assert r["seed"]==s and r["pct"]==pct and r["prefix_sha256"]==c["initial_sha256"]
            assert r["train"]["windows"]==c["windows"]
            assert (r["train"]["start"],r["train"]["stop"])==(120,360)
            assert r["coord"]["chosen"]=="axes" and r["axes_relative"]<1e-5
            assert r["coord"]["gradients"]==12 and not r["coord"]["trial_steps"]
            assert r["initial"]["params"]==r["final"]["params"]==c["fixed"]["params"]
            assert r["minimum"]==math.ceil(c["selected"]*pct/600)
            assert r["plan"]["loss"]>=p["global_plan"]["loss"]
            lower = {k:64 if ".mlp." in k else 48 for k in p["groups"]} if mode.startswith("projection") else {}
            assert r.get("minimum_rank",{})==lower
            first.append(check_plan(p,r["plan"],c["selected"],r["minimum"],lower,resolve))
        scores(mode,[r["final"] for r in rows],refs)
        print(" first-two percent",*[round(v,4) for v in first])
        print(" initial test",mean(r["initial"]["test"]["ppl"] for r in rows))
        print(" teacher shift max",max(r["teacher_relative"] for r in rows),
              "axes shift max",max(r["axes_relative"] for r in rows))
        print(" proxy ratio median",median(r["plan"]["loss"]/p["global_plan"]["loss"]
                                           for r,p in zip(rows,profiles)))
        print(" median allocation including compact, calibration, training seconds",
              median(r["plan_s"] for r in rows),
              median(r["coord"]["calibration_s"]+r["coord"]["search_s"] for r in rows),
              median(r["train"]["seconds"] for r in rows))


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--archive",type=Path)
    cli.add_argument("--seeds",type=int,nargs="+",default=SEEDS)
    cli.add_argument("--resolve",action="store_true",help="repeat dynamic programs with wittpath")
    cli.add_argument("--primary",action="store_true",help="skip the projection-level follow-up")
    args = cli.parse_args()
    if args.archive:
        archive(args.archive)
    else:
        audit(args.seeds,args.resolve,args.primary)
