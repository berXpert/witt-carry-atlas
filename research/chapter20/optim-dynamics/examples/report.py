"""Verify preserved and approximate optimizer trajectories from shipped JSON."""
import argparse
import json
import math
from pathlib import Path
from statistics import mean,median,stdev


ROOT = Path(__file__).resolve().parents[1]/"results"
SEEDS = (35,58,81,104,127,150)


def read(name):
    return json.loads((ROOT/f"{name}.json").read_text())


def verify(row,ref,wiki=False):
    for split in ("valid","test"):
        u,v = row[split],ref[split]
        assert u["tokens"]==v["tokens"]==(32768 if wiki else (24448 if split=="valid" else 24832))
        assert u["bytes"]==v["bytes"]
        assert math.isclose(math.exp(u["nats"]/u["tokens"]),u["ppl"])
        assert math.isclose(u["nats"]/math.log(2)/u["bytes"],u["bpb"])
    assert row["params"]==ref["params"]


def train():
    old = read("previous")["rows"]
    print("test means in the Shakespeare controls")
    for k in ("dense","fixed","pairs","evolving","block"):
        print(k,mean(row[k]["test"]["ppl"] for row in old.values()))
    for kind,mode,seeds in [("dense","fp32",(35,)),("wiki","fp32",SEEDS[:3]),
                            ("wiki","partition",SEEDS[:3]),
                            *[("compact",q,SEEDS) for q in ("fp32","raw16","rms16","fused","partition")]]:
        rows = []
        first = []
        for s in seeds:
            data = read(f"train-{kind}-{mode}-{s}")
            history = old[str(s)]
            assert (data["seed"],data["kind"],data["storage"])==(s,kind,mode)
            if mode in ("fused","partition"):
                assert data["program"] is None
            else:
                assert data["program"] in range(4)
            ref = history["dense" if kind=="dense" else "block"]
            stream = history["windows"]
            if kind=="wiki":
                base = read(f"long-run-{s}")
                r = read(f"replay-{s}")
                stream = r["windows"]
                assert base["windows"]==stream
                ref = base["runs"]["floor"]["final"]
                assert ref==r["final"] and r["losses"]==base["runs"]["floor"]["loss"]
                assert r["previous"]==r["current"]==data["prior"]
            elif kind=="dense":
                r = read("paired-dense-35")
                assert r["original"]==r["suffix"]==data["prior"]
            else:
                r = read(f"run-full-{s}")
                assert data["prior"]==r["digest"]==history["block_digest"]
                assert ref==r["final"] and r["losses"][39::40]==history["trace"]
            assert data["windows"]==stream==r["windows"] and data["baseline"]==ref
            assert len(data["losses"])==(480 if kind=="wiki" else 240)
            assert all(math.isfinite(x) for x in data["losses"])
            assert data["moment_bytes"]==ref["params"]*(8 if mode in ("fp32","fused","partition") else 4)
            verify(data["final"],ref,kind=="wiki")
            if mode in ("fp32","partition"):
                assert data["digest"]==data["prior"] and data["final"]==ref
                if kind!="dense":
                    assert data["losses"]==r["losses"]
            else:
                first.append(next((i+1 for i,(x,y) in enumerate(zip(data["losses"],r["losses"]))
                                   if x!=y),None))
            rows.append(data)
        delta = [d["final"]["test"]["ppl"]-d["baseline"]["test"]["ppl"] for d in rows]
        print(kind,mode,"mean moment MB",mean(d["moment_bytes"] for d in rows)/1.e6,
              "mean validation and test",*(mean(d["final"][k]["ppl"] for d in rows)
                                            for k in ("valid","test")))
        print("identical",sum(d["digest"]==d["prior"] for d in rows))
        print("test",*[round(d["final"]["test"]["ppl"],5) for d in rows])
        print("test delta vs historical, SD, wins",mean(delta),stdev(delta) if len(delta)>1 else "-",
              sum(a<0 for a in delta),"first different loss",first)
    print("WikiText-2 dense",mean(read(f"long-run-{s}")["runs"]["dense"]["final"]["test"]["ppl"]
                                   for s in SEEDS[:3]))


def frames():
    rows = []
    for s in SEEDS[:3]:
        r = read(f"frame-{s}")
        ref = read(f"run-full-{s}")
        assert r["seed"]==s and r["windows"]==ref["windows"]
        assert r["digest"]==r["reference"]==ref["digest"]
        assert r["history"]["transport"]==ref["losses"]
        assert len(r["history"]["ordinary"])==224
        assert r["final"]["transport"]==r["prior"]==ref["final"]
        verify(r["final"]["ordinary"],r["prior"])
        assert [a["offset"] for a in r["events"]]==[16,64,128,192]
        for e in r["events"]:
            assert 0<e["changed"]<=e["axes"]
            assert 0<e["after"]<=e["before"] and 0<e["low"]<=e["high"]<=64
        if s==35:
            assert set(r["same"])==set("logits loss grad clip weights exp_avg exp_avg_sq step".split())
            assert set(r["same"].values())=={240}
        rows.append(r)
        print(s,"transport and direct test",*(r["final"][k]["test"]["ppl"] for k in ("transport","ordinary")))
    events = [e for r in rows for e in r["events"]]
    print("axes changed",min(e["changed"] for e in events),max(e["changed"] for e in events),
          "mean fraction",mean(e["changed"]/e["axes"] for e in events))
    print("mean moment proxy saving %",mean(100*(1-e["after"]/e["before"]) for e in events))
    for name in ("transport","ordinary"):
        print(name,"test mean",mean(r["final"][name]["test"]["ppl"] for r in rows))


def compare():
    for s in SEEDS[:3]:
        record = read(f"check-{s}")
        assert record["seed"]==s and record["steps"]==20
        gap = record["first"]
        assert gap["stream"]==gap["partition"]=={}
        print(s,"fused",gap["fused"])
        assert gap["fused"]["exp_avg_sq"]["at"]==2
    followup = [read(f"dispatch-{s}") for s in SEEDS[:3]]
    print("calibration sizes accepted",followup[0]["accepted_sizes"])
    for s,d in zip(SEEDS,followup):
        assert d["seed"]==s and d["windows"]==read(f"timing-{s}")["windows"]
        assert d["digests"]["dense"]==d["digests"]["dense_partition"]
        assert d["digests"]["suffix"]==d["digests"]["partition"]==d["digests"]["stream"]
        assert d["accepted_sizes"]==followup[0]["accepted_sizes"]
        for v in d["times"].values():
            assert all(len(samples)==18 and min(samples)>0 for samples in v.values())
    for k in followup[0]["times"]:
        both = [[median(d["times"][k][metric]) for d in followup] for metric in ("total","optimizer")]
        print("followup",k,*(round(median(v),4) for v in both),*(round(x,4) for x in both[0]))


def timings():
    runs = [read(f"timing-{s}") for s in SEEDS[:3]]
    for s,r in zip(SEEDS,runs):
        assert r["seed"]==s
        assert r["digests"]["dense"]==r["digests"]["dense_stream"]
        assert all(r["digests"]["block"]==r["digests"][k] for k in ("suffix","stream","frame"))
        for measures in r["times"].values():
            assert all(len(seq)==18 and min(seq)>0 for seq in measures.values())
    print("timings, median total and optimizer ms, matches, per-seed total ms")
    for k in runs[0]["times"]:
        both = [[median(d["times"][k][metric]) for d in runs] for metric in ("total","optimizer")]
        eq = sum(d["digests"][k]==d["digests"]["dense" if k.startswith("dense") else "block"]
                 for d in runs)
        print(k,*(round(median(v),4) for v in both),eq,*(round(x,4) for x in both[0]))
    print("median frame discovery ms",median(d["discovery_s"] for d in runs)*1000)
    for k in ("dense","block","full"):
        print("archived",k,median(median(read(f"speed-{s}")["train"][k]) for s in SEEDS[:3]))


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--skip-speed",action="store_true")
    train()
    frames()
    if not cli.parse_args().skip_speed:
        timings()
        compare()
