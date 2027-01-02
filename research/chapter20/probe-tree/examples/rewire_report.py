"""Validate the direct-training study and summarize per-seed results."""
import argparse
import json
from statistics import mean

from examples.rewire import ROOT,RANK,VARIANTS,SEEDS,EVENTS,tag,build,init_order


def main(checkpoints):
    if checkpoints:
        import torch
        from witthier.model import HierarchyLM
        from witttree.model import projections
        from wittprobe.rewire import Rewire,Swap
        torch.set_num_threads(1)
    ref = json.loads((RANK/"results/baselines.json").read_text())
    print("family method valid test accuracy swaps extra_forwards")
    for family in ("tree","flat"):
        for name in VARIANTS if family=="tree" else ("static","interleave","interleave_random"):
            rows = []
            for seed in SEEDS:
                key = tag(family,name,seed)
                r = json.loads((ROOT/"results"/(key+".json")).read_text())
                assert (r["name"],r["family"],r["seed"])==(name,family,seed)
                assert r["windows"]==ref["sampling"]["main"]["windows_sha256"][str(seed)]
                assert r["sha256"]==ref["corpus"]["sha256"]
                assert r["params"]*4+r["index_bytes"]==358916
                assert (r["targets"],r["valid"]["n"],r["test"]["n"])==(614400,55712,55712)
                assert r["swaps"]==sum(len(e["swaps"]) for e in r["events"])
                if r["events"]:
                    assert sorted(EVENTS)==[e["step"] for e in r["events"]]
                for e in r["events"]:
                    if e["forwards"]:
                        assert e["after"]<=e["before"]
                        assert bool(e["swaps"])==(e["after"]<e["before"])
                if name.endswith("_blind"):
                    pair = tag(family,name.removesuffix("blind")+"random",seed)
                    control = json.loads((ROOT/"results"/(pair+".json")).read_text())
                    assert [len(e["swaps"]) for e in control["events"]]==[
                        len(e["swaps"]) for e in r["events"]]
                if checkpoints:
                    m = build(seed,family,name)
                    init_order(m,name,seed,family)
                    Rewire(m).apply(Swap(**s) for e in r["events"] for s in e["swaps"])
                    restored,_ = HierarchyLM.load(ROOT/"dist"/(key+".pt"))
                    assert m.layout==restored.layout
                    assert all(p.hierarchy==q.hierarchy for (_,_,p),(_,_,q)
                               in zip(projections(m),projections(restored)))
                rows.append(r)
            print(family,name,*(round(mean(row[split][k] for row in rows),5)
                  for split,k in [("valid","ppl"),("test","ppl"),("test","acc")]),
                  [r["swaps"] for r in rows],round(mean(r["additional_forwards"] for r in rows),1))


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--checkpoints",action="store_true")
    main(cli.parse_args().checkpoints)
