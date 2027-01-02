"""Replay subspace, nanochat and timing summaries from saved records."""
from argparse import ArgumentParser
import json
from pathlib import Path
from statistics import mean,median

ROOT = Path(__file__).resolve().parents[1]
SEEDS = (35,58,81)


def read(name):
    return json.loads((ROOT/"results"/("invariant-"+name+".json")).read_text())


def history():
    folder = ROOT.parent/"tree-planner/results"
    if not folder.parent.is_dir():
        folder = ROOT.parents[3]/"witt-vela-tree-planner/research/chapter20/tree-planner/results"
    records = [json.loads((folder/f"scale-dense-{s}.json").read_text()) for s in SEEDS]
    (ROOT/"results"/"invariant-history.json").write_text(json.dumps(records,indent=2)+"\n")


def language():
    previous = read("history")
    print("reference final",mean(r["final"]["test"] for r in previous))
    for mode in ("dense","invariant","independent","shared","previous","independent-act","shared-act"):
        rows = [read(f"lm-{mode}-{s}") for s in SEEDS]
        for a,b in zip(rows,previous):
            for key in ("corpus","revision","seed"):
                assert a[key]==b[key]
            if mode=="dense":
                assert abs(a["initial"]["test"]-b["initial"]["test"])<1e-5
            if "train" in a:
                assert a["train"]["windows"]==b["train"]["windows"]
                assert len(a["train"]["trace"])==3
        print(mode,rows[0]["qkv_elements"],
              round(mean(mean(r["activation_errors"]) for r in rows),6),
              round(mean(r["logit_error"] for r in rows),6),
              *(round(mean(r["initial"][k] for r in rows),5) for k in ("valid","test")),
              *(round(mean(r["final"][k] for r in rows),5) for k in ("valid","test") if "final" in rows[0]))
        if "final" in rows[0]:
            print("  tests",*(round(r["final"]["test"],6) for r in rows))


def controls():
    rows = [read(str(seed)) for seed in SEEDS]
    for mode in rows[0]["controls"]:
        data = [r["controls"][mode] for r in rows]
        print(mode,*(round(median(r[k] for r in data),7) for k in
                     ("identity","initial","weight","worst","svd","previous","setup_s")))
        print(" chain",*[round(median(r["chain"][k] for r in data),7) for k in
                          ("dense_compiled","compiled","svd","previous")])
        print(" ms",{k:round(median(r["ms"][k] for r in data),5) for k in data[0]["ms"]})
    for batch in (1,16):
        banks = [b for r in rows for b in r["timing"]["banks"] if b["batch"]==batch]
        full = [r["timing"]["full"][str(batch)] for r in rows]
        print("bank",batch,{k:round(median(r["ms"][k] for r in banks),6) for k in banks[0]["ms"]})
        print("all",batch,{k:round(median(r[k] for r in full),6) for k in full[0]})


if __name__=="__main__":
    parser = ArgumentParser()
    parser.add_argument("--history",action="store_true")
    parser.add_argument("--lm-only",action="store_true")
    args = parser.parse_args()
    if args.history:
        history()
    else:
        language()
        if not args.lm_only:
            controls()
