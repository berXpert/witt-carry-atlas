"""Audit the ten CPU records and compare prior parameter digests. Standard library only."""
import json
import math
from pathlib import Path
from statistics import mean,median


ROOT = Path(__file__).resolve().parents[1]/"results"
SEEDS = (35,58,81)


def read(stem):
    return json.loads((ROOT/f"{stem}.json").read_text())


def check_work(row,n):
    budget = row["vocab"]*n
    w = row["flushed"]
    assert sum(w.values())==budget
    assert row["work"]["active"]==w["active"]
    assert all(0<=row["work"][k]<=v for k,v in w.items())
    if "counts" in row:
        counts = row["counts"]
        assert len(counts)==n
        assert all(0<a<=b<=row["vocab"] for a,b in counts)
        assert w["active"]==sum(a for a,b in counts)
        assert sum(b for a,b in counts)==w["active"]+w["replayed"]
        assert all(b<=d<=b+c for (_,b),(c,d) in zip(counts,counts[1:]))
    return [w[k]/budget for k in ("active","replayed","decay_only")]


def stats(rows,n):
    fractions = list(zip(*(check_work(r,n) for r in rows)))
    print("mean % active/replayed/decay-only",*[round(100*mean(v),4) for v in fractions])
    print("seen",*[r["counts"][-1][1] if "counts" in r else r["seen"] for r in rows])


def compare(a,b):
    print("median total or per-step ms",*[round(median(v),4) for v in (a,b)],
          "median paired dense/replay",round(median(i/j for i,j in zip(a,b)),4))


def main():
    hist = read("previous")["rows"]
    print("synthetic optimizer")
    synth = read("lazy-control")
    assert tuple(r["seed"] for r in synth)==SEEDS
    for r in synth:
        assert r["steps"]==48 and r["rows"]==96 and r["vocab"]==16384 and r["width"]==128
        assert r["work"]["active"]==r["rows"]*r["steps"]
        assert r["dense"]["digest"]==r["replay"]["digest"]
        assert max(r["replay"]["read_error"])==0<max(r["skip"]["read_error"])
        for arm in ("dense","skip","replay"):
            assert len(r[arm]["ms"])==len(r[arm]["read_error"])==48
            assert all(math.isfinite(x) and x>0 for x in r[arm]["ms"])
    stats(synth,48)
    compare([sum(r["dense"]["ms"]) for r in synth],
            [sum(r["replay"]["ms"])+r["setup_ms"]+r["flush_ms"] for r in synth])
    print("peak stale read",max(max(r["skip"]["read_error"]) for r in synth))
    starts = {}
    for src in ("start","large-prefix"):
        print(src)
        trials = [read(f"lazy-{src}-{s}") for s in SEEDS]
        stats(trials,32)
        for s,r in zip(SEEDS,trials):
            ref = hist[str(s)]
            assert r["seed"]==s and r["source"]==src
            assert len(r["tables"])==4 and set(r["tables"].values())=={384} and r["vocab"]==1024
            assert r["revision"]==ref["revision"] and r["tokenizer"]==ref["tokenizer"]
            if src=="start":
                starts[s] = r
                assert r["params"]==ref["block"]["params"]
            else:
                assert r["params"]==ref["dense"]["params"]
                assert r["checkpoint"]==ref["initial_sha256"]
                for key in ("windows","counts","corpus","work","flushed"):
                    assert r[key]==starts[s][key]
            for k in ("loss","norm","final","moments"):
                assert r["reference"][k]==r["replay"][k]
            for arm in ("reference","replay"):
                for k in ("step_ms","optimizer_ms","loss","norm"):
                    values = r[arm][k]
                    assert len(values)==32 and all(math.isfinite(x) and x>0 for x in values)
        for key in ("optimizer_ms","step_ms"):
            print(key)
            compare([mean(r["reference"][key]) for r in trials],
                    [mean(r["replay"][key])+(r["flush_ms"]+1000*r["setup_s"])/32 for r in trials])
    print("historical 240-update suffix")
    rows = [read(f"lazy-suffix-{s}") for s in SEEDS]
    for s,r in zip(SEEDS,rows):
        ref = hist[str(s)]
        assert s==r["seed"] and r["initial"]==starts[s]["initial"]
        assert r["counts"][:32]==starts[s]["counts"] and r["windows"]==ref["windows"]
        assert r["digest"]==ref["block_digest"] and r["final"]==ref["block"]
    stats(rows,240)
    print("mean test ppl compact vs dense",mean(r["final"]["test"]["ppl"] for r in rows),
          mean(hist[str(s)]["dense"]["test"]["ppl"] for s in SEEDS))
    print("All recorded optimizer checks passed.")


if __name__=="__main__":
    main()
