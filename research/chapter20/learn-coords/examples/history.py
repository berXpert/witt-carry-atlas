"""Snapshot prior controlled results using only their tracked JSON records."""
from pathlib import Path
import json

PRIOR = "57e4e67a1dea2fdb90ee64e08292a82f6f136c6d"


def main():
    previous = Path(__file__).resolve().parents[2]/"tree-planner/results"
    if not previous.parent.is_dir():
        previous = Path(__file__).resolve().parents[5]/"witt-vela-tree-planner/research/chapter20/tree-planner/results"
    saved = {}
    for seed in (35,58,81,104,127,150):
        for mode in ("dense","balanced","fisher","balancedquarter","quarter",
                     "dense-300","balanced-300","fisher-300"):
            f = previous/f"scale-{mode}-{seed}.json"
            if not f.exists():
                continue
            r = json.loads(f.read_text())
            row = {k:r[k] for k in ("seed","mode","cut","revision","corpus","initial","final")}
            row["windows"] = r["train"]["windows"]
            if "middle_train" in r:
                row["middle_windows"] = r["middle_train"]["windows"]
            if "intervention" in r:
                row["ranks"] = r["intervention"]["ranks"]
            saved[f"{mode}-{seed}"] = row
    assert len(saved)==33
    Path("results/previous.json").write_text(json.dumps(dict(commit=PRIOR,rows=saved),indent=2)+"\n")


if __name__=="__main__":
    main()
