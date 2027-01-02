"""Replay the recorded GPT-2 experiment using only the Python standard library."""
import json
import math
from pathlib import Path
from statistics import mean,median

SEEDS = (35,58,81)
PRIMARY = ("dense","svd","axes","drift","periodic","svd-drift","svd-scale","svd-guard","svd-pairs")
RATE = ("dense","svd","axes","svd-drift","svd-scale","svd-guard","svd-pairs")


def read(name):
    return json.loads(Path(f"results/gpt2-{name}.json").read_text())


def validate_score(row):
    for split in ("test","valid"):
        result = row[split]
        assert result["targets"]==2048
        assert math.isclose(math.exp(result["nll"]),result["ppl"])


def check(mode,seed,row,cache,control,lr):
    assert (mode,seed)==(row["mode"],row["seed"])
    assert row["revision"]==cache["revision"] and row["corpus"]==cache["corpus"]
    assert row["windows"]==control["windows"] and row["lr"]==lr
    assert row["batch"]==4 and row["steps"]==len(row["times"])==len(row["loss"])==100
    assert row["trainable"]==(2360064 if mode=="dense" else 246528)
    assert row["rank"]==(None if mode=="dense" else 64)
    assert max(row["merged_relative"],row["initial_relative"])<1e-5
    assert all(math.isfinite(t) and t>0 for t in row["loss"]+row["times"])
    assert math.isclose(sum(row["times"]),row["train_s"])
    assert math.isclose(median(row["times"])*1000,row["step_ms"])
    validate_score(row["final"])
    scheduled = [] if mode in ("dense","svd","axes") else list(range(20,101,20))
    if mode=="svd-pairs":
        scheduled = list(range(5,101,5))
    assert [e["step"] for e in row["events"]]==scheduled
    if mode=="svd-guard":
        for e in row["events"]:
            assert bool(e["proposed"]) and bool(e["changed"])==e["accepted"]
            assert (e["trial_loss"]<e["before_loss"])==e["accepted"]
        if not any(e["accepted"] for e in row["events"] if e["step"]<100):
            assert row["loss"]==control["loss"]
            for k in ("valid","test"):
                assert abs(row["final"][k]["nll"]-control["final"][k]["nll"])<1e-5


def replay():
    cache = read("cache")
    assert cache["params"]==124439808 and cache["scored"]==16 and cache["context"]==64
    assert max(cache["checks"].values())<1e-4
    frozen = read("frozen")
    validate_score(frozen)
    verify = read("merged")
    assert verify["revision"]==cache["revision"]
    for k,result in verify["checks"].items():
        baseline = read("svd-guard-35")["final"][k]["nll"]
        assert math.isclose(abs(result["nll"]-baseline),result["delta"])
        assert result["delta"]<1e-5 and result["worst"]<.001
    print("Cache seconds",sum(v["seconds"] for v in cache["splits"].values()))
    print("Frozen",frozen)
    print("mode   valid   test  test-by-seed   train-s  setup-s   median-ms  changed<100  changed<=100")
    for prefix,modes,lr in (("",PRIMARY,.0001),("rate-",RATE,.0003)):
        for mode in modes:
            rows = [read(f"{prefix}{mode}-{i}") for i in SEEDS]
            for i,row in zip(SEEDS,rows):
                control = read(f"{prefix}svd-{i}")
                assert control["windows"]==read(f"svd-{i}")["windows"]
                check(mode,i,row,cache,control,lr)
            changed = [e["step"] for r in rows for e in r["events"] if e["changed"]]
            tests = [r["final"]["test"]["ppl"] for r in rows]
            print(prefix+mode,round(mean(r["final"]["valid"]["ppl"] for r in rows),3),
                  round(mean(tests),3),[round(t,3) for t in tests],
                  round(median(r["train_s"] for r in rows),3),
                  round(median(r["setup_s"]+r["calibration_s"] for r in rows),3),
                  round(median(r["step_ms"] for r in rows),2),
                  sum(step<100 for step in changed),len(changed))


if __name__=="__main__":
    replay()
