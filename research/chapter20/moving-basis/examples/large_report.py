"""Recompute the enlarged-study tables and verify paired streams from JSON."""
import argparse
import json
import math
from pathlib import Path
from statistics import mean,median

ROOT = Path(__file__).resolve().parents[1]/"results"


def read(mode,s):
    return json.loads((ROOT/f"large-{mode}-{s}.json").read_text())


def verify_data(seeds):
    from hashlib import sha256
    import torch
    from examples.large import corpus

    torch.set_num_threads(1)
    c = corpus()
    for seed in seeds:
        gen = torch.Generator().manual_seed(seed+1000)
        prefix = read("prefix",seed)
        assert c.metadata==prefix["corpus"]
        for log in (prefix["prefix"],read("dense",seed)["train"]):
            digest = sha256()
            for _ in range(log["start"],log["stop"]):
                for x in c.batch(prefix["batch"],gen):
                    digest.update(x.numpy().tobytes())
            assert log["windows"]==digest.hexdigest()
    print("recreated BPE and paired train windows for",len(seeds),"seeds")


def timing(seeds):
    trials = [read("timing",s) for s in seeds]
    for seed,r in zip(seeds,trials):
        assert r["seed"]==seed
        assert [x["updates"] for x in r["response"]]==[0,1,8]
        assert r["response"][0]["relative"]<1e-5 and r["paired_response"][0]["relative"]<1e-5
        for response in (r["response"],r["paired_response"]):
            assert [e["updates"] for e in response]==[0,1,8]
            assert all(-1<=e["cosine"]<=1 and e["ratio"]>0 for e in response[1:])
        for key,row in r["samples"].items():
            assert len(row["forward_ms"])==12 and len(row["update_ms"])==50
            assert 0<=row["controller_ms"]<sum(row["update_ms"])
            assert (row["controller_ms"]>0)==(key in ("evolving","pairs"))
    print("timing seeds",seeds)
    for key in ("dense","fixed","evolving","pairs"):
        trials_for_mode = [r["samples"][key] for r in trials]
        print(key,"median forward, median step, mean step, controller ms per step",
              *(round(median(fn(row) for row in trials_for_mode),4)
                for fn in (lambda x:median(x["forward_ms"]),lambda x:median(x["update_ms"]),
                           lambda x:mean(x["update_ms"]),lambda x:x["controller_ms"]/50)))
    print("logit path after first event")
    for r in trials:
        print(r["seed"],r["response"],r["paired_response"])


def group(seeds):
    print("seeds",seeds)
    prefix = [read("prefix",s) for s in seeds]
    student = [read("student",s) for s in seeds]
    modes = ("dense","fixed","evolving","pairs")
    runs = {k:[read(k,s) for s in seeds] for k in modes}
    early_shares,full_ranks = [],[]
    for i,(s,p,t) in enumerate(zip(seeds,prefix,student)):
        assert p["seed"]==t["seed"]==s
        assert p["corpus"]==prefix[0]["corpus"] and p["config"]==prefix[0]["config"]
        assert p["batch"]==4 and p["cut"]==120 and p["total"]==360 and p["lr"]==.0015
        assert t["fit"]["ranks"]==t["ranks"] and len(t["ranks"])==36
        count = biases = early = 0
        for name,rank in t["ranks"].items():
            assert 16<=rank<=384 and rank%16==0
            factors = rank*(768 if ".attn." in name else 1920)
            bias = 1536 if name.endswith(".c_fc") else 384
            count += factors
            biases += bias
            if int(name.split(".")[2])<2:
                early += factors+bias
        early_shares.append(early/(count+biases))
        full_ranks.append(sum(rank==384 for rank in t["ranks"].values()))
        assert t["fit"]["selected_parameters"]==count+biases<=t["budget"]==5308416
        assert t["fit"]["method"]=="fisher" and t["fit"]["reverse_products"]==4
        assert t["coordinate"]["gradients"]==12 and t["coordinate"]["trial_steps"]==0
        assert t["relative"]<1e-5 and t["coordinate"]["chosen"]=="axes"
        d,f,e,q = (runs[k][i] for k in modes)
        assert d["train"]["windows"]==f["train"]["windows"]==e["train"]["windows"]
        assert f["initial_sha256"]==e["initial_sha256"]
        assert f["train"]["trace"][0]==e["train"]["trace"][0]
        assert d["final"]["params"]==p["initial"]["params"]==12583166
        assert f["final"]["params"]==e["final"]["params"]==t["initial"]["params"]
        assert e["final"]["params"]==d["final"]["params"]-2*t["budget"]+t["fit"]["selected_parameters"]
        for mode,r in zip(modes,(d,f,e,q)):
            assert r["revision"]==p["revision"]==t["revision"] and r["seed"]==s and r["mode"]==mode
            assert r["corpus"]==p["corpus"]["sha256"] and r["tokenizer"]==p["corpus"]["tokenizer"]
            assert (r["train"]["start"],r["train"]["stop"])==(120,360)
            for split,nt,nb in (("valid",24448,55647),("test",24832,55600)):
                score = r["final"][split]
                assert score["tokens"]==nt and score["bytes"]==nb
                assert math.isclose(score["bpb"],score["nats"]/nb/math.log(2))
                assert math.isclose(math.log(score["ppl"]),score["nats"]/nt)
        assert q["train"]["windows"]==f["train"]["windows"]
        assert f["initial_sha256"]==q["initial_sha256"] and q["final"]["params"]==f["final"]["params"]
        assert [r["step"] for r in q["train"]["events"]]==list(range(145,361,25))
        for event in q["train"]["events"]:
            data = event["event"]
            assert data["step"]==event["step"]-120 and data["history_bytes"]==count*2
            assert data["pairs"]*2==sum(t["ranks"].values())
        events = e["train"]["events"]
        assert [r["step"] for r in events]==[170,220,270,320]
        for event in events:
            data = event["event"]
            assert data["step"]==event["step"]-120
            assert set(data["gain"])==set(t["ranks"])
            assert data["history_bytes"]==count*9*4
            assert set(data["changed"])=={k for k,v in data["gain"].items() if v>.04}
    for name,rows in (("prefix",prefix),("student",student),*runs.items()):
        metric = "initial" if name in ("prefix","student") else "final"
        scores = [r[metric] for r in rows]
        print(name,sorted(set(z["params"] for z in scores)),"valid ppl/bpb, test ppl/bpb",
              *(round(mean(z[split][k] for z in scores),6)
                for split in ("valid","test") for k in ("ppl","bpb")),
              "test by seed",*[round(z["test"]["ppl"],5) for z in scores])
    for name,rows in runs.items():
        print(name,"median step ms, mean step ms, continuation seconds, controller seconds",
              *(round(median(r["train"][k] for r in rows),4)
                for k in ("median_ms","mean_ms","seconds","controller_seconds")))
    for arm,label in (("fixed","dense"),("evolving","dense"),("evolving","fixed"),("pairs","fixed")):
        changes = [a["final"]["test"]["ppl"]-b["final"]["test"]["ppl"] for a,b in zip(runs[arm],runs[label])]
        print(arm,"vs",label,"test percent, wins",
              round(100*mean(changes)/mean(b["final"]["test"]["ppl"] for b in runs[label]),4),
              sum(v<0 for v in changes))
    print("fraction of selected parameters in first two blocks",early_shares)
    print("full-rank projection counts",full_ranks)
    print("fraction of proposals accepted by boundary",
          [mean(len(r["train"]["events"][i]["event"]["changed"])/36 for r in runs["evolving"])
           for i in range(4)])
    print("max pre-restart logit change",max(r["relative"] for r in student))
    print("median fitting and axes seconds",median(r["fit"]["fit_seconds"]+r["fit"]["search_seconds"] for r in student),
          median(r["coordinate"]["calibration_s"]+r["coordinate"]["search_s"] for r in student))
    print("changes across 36 projections, grouped by trial")
    for run in runs["evolving"]:
        events = [r["event"] for r in run["train"]["events"]]
        print(run["seed"],[len(ev["changed"]) for ev in events],
              len(set.union(*(set(ev["changed"]) for ev in events))),"unique",
              "peak tracked MiB",round(max(ev["history_bytes"] for ev in events)/2**20,3))


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",type=int,nargs="+",default=[35,58,81,104,127,150])
    cli.add_argument("--verify-data",action="store_true")
    cli.add_argument("--timing",action="store_true",help="include the three initial trials")
    args = cli.parse_args()
    group(args.seeds)
    if args.timing:
        timing([35,58,81])
    if args.verify_data:
        verify_data(args.seeds)
