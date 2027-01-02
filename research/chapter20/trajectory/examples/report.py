"""Recompute selection, trajectory, activation and CPU comparisons from JSON."""
import argparse
from pathlib import Path
from statistics import mean,median
import json
import math

ROOT = Path(__file__).resolve().parents[1]/"results"
SEEDS = (35,58,81,104,127,150)
OLD = "821aee3ea96ce530dffd0fd2e5145eafc2f7f3ea"


def read(key):
    return json.loads((ROOT/(key+".json")).read_text())


def controls():
    meta = read("budget-controls")
    assert meta["commit"]==OLD
    return [meta["rows"][str(s)] for s in SEEDS]


def summarize(key,rows):
    for row in rows:
        for split in ("valid","test"):
            v = row[split]
            assert v["tokens"]==dict(valid=24448,test=24832)[split]
            assert math.isclose(math.exp(v["nats"]/v["tokens"]),v["ppl"])
    print(key,*(round(mean(r[split]["ppl"] for r in rows),6) for split in ("valid","test")),
          "test bpb",round(mean(r["test"]["bpb"] for r in rows),6))


def selection():
    ref = controls()
    runs = [read(f"select-{s}") for s in SEEDS]
    scores = {"global":[z["fixed"] for z in ref]}
    for pct in (50,90):
        label = f"floor{pct}"
        data = [read(f"budget-{pct}-{s}") for s in SEEDS]
        for i,r in enumerate(data):
            assert r["plan"]["ranks"]==runs[i]["ranks"][label]
            assert r["train"]["windows"]==ref[i]["windows"]
        scores[label] = [r["final"] for r in data]
    policies = {k:[] for k in ["fit","one","path","pilot_loss"]}
    for i,(s,row) in enumerate(zip(SEEDS,runs)):
        assert row["seed"]==s and row["ranks"]["global"]==ref[i]["ranks"]
        r = row["selection"]
        diag = r["diagnostics"]
        for k,t in diag.items():
            assert [x["step"] for x in t]==[0,1,4,12]
            assert math.isclose(r["scores"][k],mean(v["error"]**2 for v in t[1:]))
            assert scores[k][i]["params"]==ref[i]["fixed"]["params"]
        assert r["choice"]==min(diag,key=r["scores"].get)
        policies["fit"].append(min(diag,key=lambda k:diag[k][0]["absolute"]))
        policies["one"].append(min(diag,key=lambda k:diag[k][1]["error"]))
        policies["path"].append(r["choice"])
        policies["pilot_loss"].append(min(diag,key=lambda k:diag[k][-1]["loss"]))
    for k in ("dense","fixed","pairs","evolving"):
        summarize(k,[r[k] for r in ref])
    for k in scores:
        summarize(k,scores[k])
    for k,v in policies.items():
        print(k,v)
        summarize(k,[scores[name][i] for i,name in enumerate(v)])
    print("median selection seconds",median(r["search_s"] for r in runs))


def frames():
    ref = controls()
    rows = [read(f"trajectory-power-{s}") for s in SEEDS]
    for s,r,c in zip(SEEDS,rows,ref):
        assert r["windows"]==c["windows"] and r["seed"]==s and r["mode"]=="power"
        assert r["tokenizer"]==c["tokenizer"] and r["revision"]==c["revision"]
        prior = read("references")["runs"][str(s)]
        assert prior["initial"]==r["initial"] and prior["trace"]==r["losses"][39::40]
        assert r["digest"]==r["reference"]==prior["digest"] and r["final"]==c["fixed"]
        assert len(r["losses"])==240 and all(math.isfinite(v) for v in r["losses"])
        assert [e["boundary"] for e in r["events"]]==[120,180,240,300]
        for e in r["events"]:
            assert 0<e["active"]<=e["coordinates"] and e["switches"]>0
            assert sum(e["methods"].values())==36 and 0<=e["relative_cost"]<=1.
        assert [v["step"] for v in r["steps"]]==[t+j for t in (120,180,240,300) for j in (1,8,24,60)]
        for v in r["steps"]:
            if s==35 or "state" in v:
                assert max(v["state"].values())==0 and v["relative"]==v["loss_difference"]==0
    summarize("unchanged", [r["final"] for r in rows])
    for k in rows[0]["quantized"]:
        q = [r["quantized"][k] for r in rows]
        summarize(k,q)
    for k in ("identity","initial","current","path"):
        print("future probe",k,*(round(mean(r["steps"][j]["logits"][k] for j in range(t,16,4)
                                             for r in rows),6) for t in range(4)))
    for t in range(4):
        windows = [r["steps"][j]["logits"] for r in rows for j in range(t,16,4)]
        print("horizon",(1,8,24,60)[t],"current vs path median, max",
              *(round(f(v[k] for v in windows),6) for f in (median,max) for k in ("current","path")),
              "wins",sum(v["path"]<v["current"] for v in windows))
    events = [e for r in rows for e in r["events"]]
    print("changed coordinates",sum(e["switches"] for e in events),
          "disagree",sum(e["current_disagrees"] for e in events),"of",36*len(events))
    for a,b in (("path","identity"),("path","current"),("post","path")):
        print(a,"beats",b,sum(r["quantized"][a]["test"]["ppl"]<r["quantized"][b]["test"]["ppl"] for r in rows))
    for s in SEEDS[:3]:
        a = read(f"ablation-{s}")
        assert a["digests"]["fixed"]==a["digests"]["power"]
        assert [r["step"] for r in a["probe"]]==[0,1,4,12,24,48]
        assert all(r["models"]["power"]["logit_gap"]==0 for r in a["probe"])
        for k in ("folded","real"):
            print(s,k,"logit gaps",*[round(r["models"][k]["logit_gap"],9) for r in a["probe"]])


def deploy():
    rows = [read(f"deploy-{s}") for s in SEEDS]
    for s,r in zip(SEEDS,rows):
        a = read(f"budget-50-{s}")
        assert r["params"]==a["plan"]["parameters"] and r["seed"]==s
        assert sum(r["choices"].values())==r["payload"]["layers"]==36
        assert r["payload"]["raw"]==sum(a["plan"]["ranks"].values())*508*4
        assert r["payload"]["packed"]==r["payload"]["raw"]//8+36*508*4
    for name in ("plain","tuned"):
        summarize(name,[r[name] for r in rows])
    print("deploy wins",sum(r["plain"]["test"]["ppl"]>r["tuned"]["test"]["ppl"] for r in rows))
    print("factor payload",rows[0]["payload"],"median reduction factor",
          median(r["payload"]["raw"]/r["payload"]["packed"] for r in rows))


def speed():
    rows = [read(f"speed-{s}") for s in SEEDS[:3]]
    print("CPU, median forward ms and mean training step ms")
    for name in rows[0]["samples"]:
        sample = [r["samples"][name] for r in rows]
        assert all(len(r["forward"])==12 and len(r["update"])==(0 if name=="exported" else 24)
                   for r in sample)
        print(name,median(median(r["forward"]) for r in sample),
              median(mean(r["update"]) for r in sample) if name!="exported" else "-")
    print("median discovery seconds",median(r["fit_s"] for r in rows))


if __name__=="__main__":
    commands = dict(selection=selection,frames=frames,deploy=deploy,speed=speed)
    cli = argparse.ArgumentParser()
    cli.add_argument("--only",choices=commands)
    args = cli.parse_args()
    for fn in ([commands[args.only]] if args.only else commands.values()):
        fn()
