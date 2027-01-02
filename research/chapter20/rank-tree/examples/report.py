"""Summarize all matched seeds. Use --verify to rescore the local tree checkpoints."""
import argparse
from collections import defaultdict
import json
from pathlib import Path
from statistics import mean,median,stdev


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT/"results"
SEEDS = (35,58,81)


def read(name):
    return json.loads((RESULTS/name).read_text())


def report(verify):
    old = read("baselines.json")
    if verify:
        import torch
        from wittrank import Corpus
        from witttree.model import TreeLM
        from examples.train import evaluate
        torch.set_num_threads(1)
        c = Corpus(ROOT/"dist/shakespeare.txt")
    rows = defaultdict(list)
    for path in sorted(RESULTS.glob("[0-9]*-*.json")):
        row = read(path)
        d,name,seed = row["width"],row["name"],row["seed"]
        assert path.stem==f"{d}-{name}-{seed}"
        ref = old["checkpoints"]["wide-joint8" if d==768 else "joint8"][str(seed)]
        assert row["params"]==ref["params"]
        groups = [4]*5 if name.startswith("uniform_") else ref["config"]["groups"]
        assert row["groups"]==groups
        assert (row["batch"],row["steps"])==((8,256) if d==768 else (16,1200))
        for layout in [row["initial"],row["layout"]]+[e["layout"] for e in row["events"]]:
            assert sum(sum(r.values()) for r in layout)==40*d//96
        if "online" in name:
            assert [e["step"] for e in row["events"]]==list(range(100,801,100))
            assert row["layout"]==row["events"][-1]["layout"]
        if "replay" in name:
            prior = read(f'96-{name.replace("replay","online")}-{seed}.json')["layout"]
            assert row["layout"]==[{h:r*(d//96) for h,r in a.items()} for a in prior]
        if verify:
            m,alphabet = TreeLM.load(ROOT/"dist"/(path.stem+".pt"))
            assert alphabet==c.alphabet and sum(p.numel() for p in m.parameters())==row["params"]
            assert json.loads(json.dumps(m.layout))==row["layout"]
            for split in ("valid","test"):
                scores = evaluate(m,c,split)
                assert scores["n"]==55712 and abs(scores["ppl"]-row[split]["ppl"])<2e-5
        rows[f"{d}-{name}"].append(row)
    assert len(rows)==17
    print("variant  valid_ppl  test_ppl  test_sd  accuracy(%)  paired_test_delta_vs_joint8")
    for key,records in rows.items():
        assert [r["seed"] for r in records]==list(SEEDS)
        ref = old["checkpoints"]["wide-joint8" if key.startswith("768-") else "joint8"]
        ppl = [r["test"]["ppl"] for r in records]
        valid = mean(r["valid"]["ppl"] for r in records)
        acc = mean(r["test"]["acc"] for r in records)
        diff = [v-ref[str(s)]["test"]["ppl"] for v,s in zip(ppl,SEEDS)]
        print(key,*(f"{v:.4f}" for v in (valid,mean(ppl),stdev(ppl),acc*100,*diff)))
    rec = read("recovery.json")["rows"]
    for name in ("flat","even","chosen"):
        r = [x for x in rec if x["name"]==name]
        assert [x["seed"] for x in r]==list(SEEDS)
        print("recovery",name,*(round(mean(x[s]["ppl"] for x in r),5)
                                for s in ("before","valid","test")))
    speed = [read(f"speed-{s}.json")["rows"] for s in SEEDS]
    print("median of seed medians, ms   forward1 forward16 generate32 train16")
    for name in speed[0]:
        runs = [s[name] for s in speed]
        if name.endswith("-metal"):
            assert all(r["state_scalars"]==s[name[:-5]+"cpu"]["state_scalars"]
                       for r,s in zip(runs,speed))
        print(name,*(round(median(r[k]["median"] for r in runs),4) for k in
                     ("forward1","forward16","generate32","train16") if k in runs[0]))
    print("max logit discrepancy",max(r["max_abs"] for s in speed for r in s.values()))
    print("differing greedy IDs",sum(r["different_ids"] for s in speed for r in s.values()))


if __name__=="__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--verify",action="store_true")
    report(cli.parse_args().verify)
