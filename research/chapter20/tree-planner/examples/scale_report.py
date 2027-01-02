"""Recheck saved stream pairing and summarize character-level nanochat trials."""
import argparse
import json
from pathlib import Path
from statistics import mean,median

ROOT = Path(__file__).resolve().parents[1]
SEEDS = (35,58,81)


def records(mode):
    return [json.loads((ROOT/f"results/scale-{mode}-{s}.json").read_text()) for s in SEEDS]


def history():
    folder = ROOT.parent/"tree-algebra/results"
    if not folder.parent.is_dir():
        folder = ROOT.parents[3]/"witt-vela-tree-algebra/research/chapter20/tree-algebra/results"
    rows = []
    for s in SEEDS:
        r = json.loads((folder/f"nano-{s}.json").read_text())
        rows.append({k:r[k] for k in ("seed","corpus","source","config","dense","fitted")})
    (ROOT/"results/scale-history.json").write_text(json.dumps(rows,indent=2)+"\n")


def report():
    old = json.loads((ROOT/"results/scale-history.json").read_text())
    for key in ("dense","fitted"):
        print("historical",key,old[0][key]["params"],
              *(round(mean(r[key][q] for r in old),5) for q in ("valid","test")),
              round(median(r[key]["batch16_ms"] for r in old),3))
    prefix = records("prefix")
    control = records("dense")
    cpu = records("cpu")
    print("mode / parameters / initial test / final valid / final test / CPU ms batch1,16")
    for mode in ["dense","fit","energy","fisher","quarter","eighth",
                 "balanced","balancedquarter","balancedeighth",
                 "balancedenergy","dense-600","fisher-600","balanced-600",
                 "dense-300","fisher-300","balanced-300"]:
        rows = records(mode)
        for j,r in enumerate(rows):
            assert r["seed"]==prefix[j]["seed"]==cpu[j]["seed"]==SEEDS[j]==old[j]["seed"]
            assert r["revision"]==prefix[j]["revision"]==old[j]["source"]
            assert r["corpus"]==prefix[j]["corpus"]==old[j]["corpus"]
            assert r["train"]["windows"]==control[j]["train"]["windows"]
            if r["cut"]!=900:
                assert r["middle_train"]["windows"]==prefix[j]["prefix"]["windows"]
            if mode.startswith("balanced"):
                base = records(mode.replace("balanced-","fisher-").removeprefix("balanced") or "fisher")[j]
                assert r["intervention"]["ranks"]==base["intervention"]["ranks"]
                assert r["balance"]["relative"]<1e-5
        assert len({r["final"]["params"] for r in rows})==1
        print(mode,rows[0]["final"]["params"],
              round(mean(r["initial"]["test"] for r in rows),5),
              *(round(mean(r["final"][q] for r in rows),5) for q in ("valid","test")),
              *(round(median(median(r["ms"][mode][k]) for r in cpu),4)
                for k in ("1","16") if mode in cpu[0]["ms"]))
    for method in ("kl","fisher","energy"):
        print(method,"fit/search seconds",
              *(round(median(r["searches"][method][k] for r in cpu),5) for k in ("fit","search")))
    balanced = sum([records(s) for s in ("balanced","balancedquarter","balancedeighth",
                                         "balancedenergy","balanced-600","balanced-300")],[])
    for label,rows in (("step-900 Fisher",balanced[:9]),("all exploratory",balanced)):
        ratios = [v for r in rows for v in r["balance"]["ratios"]]
        print(label,"up/down norm ratio min/median/max",min(ratios),median(ratios),max(ratios))
    print("max relative logit difference at reparameterization",max(r["balance"]["relative"] for r in balanced))


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--history",action="store_true")
    if cli.parse_args().history:
        history()
    else:
        report()
