"""Recompute paired results and audit selection, scores, traces and MAC counts."""
import json
import math
from pathlib import Path
from statistics import mean,median,stdev


ROOT = Path(__file__).resolve().parents[1]/"results"
SEEDS = (35,58,81,104,127,150)
N,ACTIVE,HEAD = 508,256,384*1024
MODES = ("full","bias","associate","fold","future")


def read(name):
    return json.loads((ROOT/(name+".json")).read_text())


def check_score(r):
    for name,n,b in (("valid",24448,55647),("test",24832,55600)):
        a = r[name]
        assert a["tokens"]==n and a["bytes"]==b
        assert math.isclose(math.exp(a["nats"]/n),a["ppl"])
        assert math.isclose(a["nats"]/math.log(2)/b,a["bpb"])


def work(ref,runs):
    # Three affine products in training. The full reduction policy only
    # shortens the forward and input-gradient products.
    table = runs["fold"]["info"]["table"]
    assert len(table)==36 and set(table)==set(ref["ranks"])
    tail = HEAD
    savings = {}
    for k,c in table.items():
        i,o,r = c["input"],c["output"],ref["ranks"][k]
        assert (c["rows"],c["rank"])==(N,r)
        assert (c["factored"],c["folded"],c["associated"])==(N*r*(i+o),N*i*o,(N+r)*i*o)
        if k.startswith("transformer.h.5.") and not k.endswith(("c_q","c_k","c_v")):
            tail += r*(i+o)
        if c["factored"]>c["folded"]:
            savings[k] = c["factored"]-c["folded"]
    total = sum(c["factored"] for c in table.values())
    assert total//N+6*9*384==ref["selected"]
    dense = N*(6*12*384**2+HEAD)
    dense_tail = (9*384**2+HEAD)*(N-ACTIVE)
    block = total+N*HEAD
    saved = tail*(N-ACTIVE)
    mac = {"dense":(dense,3*dense),"dense_suffix":(dense-dense_tail,3*dense-2*dense_tail),
           "block":(block,3*block),"full":(block-saved,3*block-2*saved),
           "bias":(block-saved,3*(block-saved))}
    for mode in ("associate","fold","future"):
        r = runs[mode]
        a = r["info"]
        assert a["table"]==table and a["before"]==total and 0<=a["relative"]<1e-4
        if mode=="future":
            test = a["search"]
            keys = sorted(savings,key=savings.get,reverse=True)
            assert test["limit"]==.2
            trials = test["trials"]
            assert [t["count"] for t in trials]==[1,(len(keys)+1)//2,len(keys)]
            for t in trials:
                assert [p["step"] for p in t["points"]]==[0,1,4]
                assert t["error"]==max(p["error"] for p in t["points"][1:])
                assert t["savings"]==sum(savings[k] for k in keys[:t["count"]])
            n = max((t["count"] for t in trials if t["error"]<=.2),default=0)
            assert keys[:n]==test["chosen"]
            delta = sum(savings[k] for k in test["chosen"])
            assert delta==test["savings"]
        elif mode=="fold":
            delta = sum(savings.values())
        else:
            delta = sum(max(0,c["factored"]-c["associated"]) for c in table.values())
        assert a["after"]==total-delta
        expected = ref["block"]["params"]-(0 if mode=="associate" else delta//N)
        assert expected==r["final"]["params"]
        mac[mode] = block-delta,3*(block-delta)
    return mac


def audit():
    previous = read("previous")
    assert previous["commit"]=="aa396c731b9ae3a7704b0b1c98fc0150144cd70d"
    assert previous["earlier"]=="821aee3ea96ce530dffd0fd2e5145eafc2f7f3ea"
    scores,workloads,traces = [],[],[]
    for s in SEEDS:
        ref = previous["rows"][str(s)]
        assert ref["revision"]=="92d63d4e8bb4df75c3b71618f31ddde2378b2bcd"
        assert ref["corpus"]=="86c4e6aa9db7c042ec79f339dcb96d42b0075e16b8fc2e86bf0ca57e2dc565ed"
        assert ref["tokenizer"]=="2a95ff2989ebc793a74d94b25698d2a10fc1ef7194aab4eec6ccf03056bd94e1"
        runs = {m:read(f"run-{m}-{s}") for m in MODES}
        table = {k:ref[k] for k in ("dense","fixed","pairs","evolving","block")}
        for m,r in runs.items():
            assert (r["mode"],r["seed"])==(m,s)
            assert r["windows"]==ref["windows"] and r["initial"]==runs["full"]["initial"]
            assert len(r["losses"])==240 and all(math.isfinite(x) for x in r["losses"])
            assert r["identical"]==(r["digest"]==ref["block_digest"])
            assert r["same_scores"]==(r["final"]==ref["block"])
            table[m] = r["final"]
        assert runs["full"]["identical"] and runs["full"]["same_scores"]
        assert runs["full"]["losses"][39::40]==ref["trace"]
        for r in table.values():
            check_score(r)
        scores.append(table)
        workloads.append(work(ref,runs))
        traces.append(runs)
        hit = runs["future"]["info"]["search"]
        print(s,"folds",len(hit["chosen"]),"/",hit["trials"][-1]["count"],"test",
              *(round(table[m]["test"]["ppl"],3) for m in ("dense","block",*MODES)))
    for kind,arm in (("compact","block"),("dense","dense")):
        p = read(f"paired-{kind}-35")
        ref = previous["rows"]["35"]
        assert p["kind"]==kind and p["seed"]==35 and p["windows"]==ref["windows"]
        assert p["original"]==p["suffix"] and p["final"]==ref[arm]
        assert set(p["same"])==set("logits loss gradient clipped weight first second age".split())
        assert all(v==240 for v in p["same"].values())
    print("arm, parameters, valid, test, paired test delta and SD vs dense, wins, delta and SD vs block, wins")
    for m in scores[0]:
        row = [a[m] for a in scores]
        def delta(base):
            d = [a[m]["test"]["ppl"]-a[base]["test"]["ppl"] for a in scores]
            return round(mean(d),4),round(stdev(d),4),sum(x<0 for x in d)
        print(m,mean(r["params"] for r in row),
              *(round(mean(r[k]["ppl"] for r in row),5) for k in ("valid","test")),
              *delta("dense"),*delta("block"))
    print("scope is the 36 projections and head, GMAC per minibatch, forward then training")
    for m in workloads[0]:
        print(m,*(round(mean(w[m][i] for w in workloads)/1e9,6) for i in (0,1)))
    for m in MODES:
        print(m,"same digest",sum(row[m]["identical"] for row in traces),
              "first different loss",*[next((i+1 for i,(a,b) in enumerate(
              zip(row[m]["losses"],row["full"]["losses"])) if a!=b),None) for row in traces])
        if traces[0][m]["info"]:
            print("median setup s, max initial gap",median(t[m]["info"]["setup_s"] for t in traces),
                  max(t[m]["info"]["relative"] for t in traces))


def longer():
    for s in SEEDS[:3]:
        replay = read(f"replay-{s}")
        original = read(f"long-run-{s}")
        for k in ("seed","initial","prefix","windows"):
            assert replay[k]==original[k]
        ref = original["runs"]["floor"]
        assert replay["reference"]==ref["checkpoint"]
        assert len(replay["losses"])==480 and replay["losses"]==ref["loss"]
        assert replay["current"]==replay["previous"] and replay["final"]==ref["final"]
        print(s,"WikiText-2 matched 480 losses, final weights, validation and test scores")


def timings():
    rows = [read(f"speed-{s}") for s in SEEDS[:3]]
    for s,row in zip(SEEDS,rows):
        assert row["steps"]==26 and row["seed"]==s
        assert row["digests"]["dense"]==row["digests"]["dense_suffix"]
        assert row["digests"]["block"]==row["digests"]["full"]
        for phase in ("score","train"):
            assert all(len(v)==24 and min(v)>0 for v in row[phase].values())
    for m in rows[0]["train"]:
        values = [[median(q[k][m]) for q in rows] for k in ("score","train")]
        print(m,"median ms forward, step",*(round(median(v),3) for v in values),
              "per seed steps",*(round(x,3) for x in values[1]))


if __name__=="__main__":
    audit()
    timings()
    longer()
