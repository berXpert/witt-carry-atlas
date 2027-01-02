"""Recompute compact tables directly from the published records. Standard library only."""
import json
from pathlib import Path
from statistics import mean,median


RESULTS = Path(__file__).resolve().parents[1]/"results"


def read(name):
    return json.loads((RESULTS/(name+".json")).read_text())


def summarize(rows,fields,keys):
    for name in sorted(set(tuple(row[k] for k in fields) for row in rows)):
        samples = [r for r in rows if tuple(r[k] for k in fields)==name]
        assert sorted(r["seed"] for r in samples)==[35,58,81]
        values = [f"{fn(samples):.5f}" for fn in keys]
        print(" ".join(name)," ".join(values))


def metric(split,k):
    return lambda rows: mean(r[split][k] for r in rows)


if __name__=="__main__":
    fits = []
    for path in RESULTS.glob("*-35.json"):
        name = path.stem[:-3]
        if name=="equal_steps":
            continue
        for seed in (35,58,81):
            r = read(f"{name}-{seed}")
            assert r["params"]*4+r["index_bytes"]==(358916 if "_bytes_" in name else 368132)
            fits.append(r)
    print("weight_error  calibration_output_error  before_ppl  valid_ppl  test_ppl  test_accuracy")
    summarize(fits,["method"],[metric("errors","weight"),metric("errors","calibration_output"),
                              metric("before","ppl"),metric("valid","ppl"),
                              metric("test","ppl"),metric("test","acc")])
    print("valid_ppl  test_ppl  test_accuracy")
    quality = read("quality")["rows"]
    for r in fits:
        found = [q for q in quality if q["mode"]=="full" and q["name"]==r["method"]
                 and q["seed"]==r["seed"]]
        assert len(found)==1 and abs(found[0]["test"]["ppl"]-r["test"]["ppl"])<2e-5
    summarize([q for q in quality if q["name"] in
               ("equal-dense1500","recovered","old_tree","learned_flat_active",
                "select_active","select_bytes_active")],
              ["name","mode"],[metric("valid","ppl"),metric("test","ppl"),metric("test","acc")])
    print("forward1  forward16  generate32  (ms)")
    timings = read("latency")["rows"]
    summarize(timings,["name","mode","device"],
              [lambda rows,k=k: median(r[k]["median"] for r in rows)
               for k in ("forward1","forward16","generate32")])
    print("max absolute logit error",max(r["max_abs"] for r in timings))
    print("different greedy IDs",sum(r["different_ids"] for r in timings))
