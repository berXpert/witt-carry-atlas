"""Check Chapter 21 against archived measurements without rerunning training."""
import json
from pathlib import Path
from statistics import mean, median
import subprocess
import sys

CH20 = Path(__file__).resolve().parents[1] / "chapter20"
OPT = CH20 / "optim-dynamics"
SEEDS = (35, 58, 81, 104, 127, 150)


def check(label, actual, expected):
    if actual != expected:
        raise SystemExit(f"{label} expected {expected}, got {actual}")
    print(label, actual)


def tree():
    rows = json.loads((CH20 / "rank-tree/results/large.json").read_text())
    n = 2**20
    row, = (r for r in rows if r["d"] == n)
    check("Tree levels", row["levels"], 17)
    count = n * (8 + 2 * row["levels"])
    check("Tree coefficients", row["params"], count)
    check("FP32 tree and dense bytes", (row["coefficient_bytes"], row["dense_bytes"]),
          (4 * count, 4 * n * n))
    check("Dense/tree coefficient ratio", round(n * n / count, 2), 24966.10)
    sample = row["sample_rows"]
    distinct = {i for i in sample if 0 <= i < n}
    check("Sampled and distinct in-range rows", (len(sample), len(distinct)), (32, 32))
    check("Sample maximum absolute error", round(row["max_abs_error"], 11), 3.8737e-7)
    check("Tree matvec ms", row["tree_ms"], 28.581542)


def read(name):
    return json.loads((OPT / "results" / f"{name}.json").read_text())


def optimizer():
    # Isolated interpreters keep the reports' assertions active even under PYTHONOPTIMIZE.
    for report in ("report", "depend_report", "lazy_report", "precision_report"):
        script = OPT / "examples" / f"{report}.py"
        subprocess.run([sys.executable, "-ISB", script], check=True, stdout=subprocess.DEVNULL)
        print("Passed", script.name)

    # report.py checks each loss and final parameter digest against the compact reference.
    for task, seeds in (("compact", SEEDS), ("wiki", SEEDS[:3])):
        for mode in ("partition", "fp32"):
            runs = [read(f"train-{task}-{mode}-{s}") for s in seeds]
            check(f"{task} {mode} matched losses", sum(len(r["losses"]) for r in runs), 1440)

    previous = read("previous")["rows"]
    dense = [previous[str(s)]["dense"]["test"]["ppl"] for s in SEEDS]
    compact = [previous[str(s)]["block"]["test"]["ppl"] for s in SEEDS]
    check("Shakespeare dense and compact mean test PPL",
          (round(mean(dense), 3), round(mean(compact), 3)), (100.545, 100.241))
    check("Compact wins", sum(c < d for c, d in zip(compact, dense)), 3)
    fused = [read(f"train-compact-fused-{s}") for s in SEEDS]
    changed = [r["seed"] for r in fused if r["digest"] != r["prior"]]
    check("Fused final digest mismatches", changed, [81])
    check("Fused mean test PPL", round(mean(r["final"]["test"]["ppl"] for r in fused), 3), 101.014)
    frames = [read(f"frame-{s}") for s in SEEDS[:3]]
    check("Transported losses matched", sum(len(r["history"]["transport"]) for r in frames), 720)
    wiki = [read(f"long-run-{s}")["runs"] for s in SEEDS[:3]]
    for mode, ppl in (("dense", 166.017), ("floor", 159.684)):
        scores = [r[mode]["final"]["test"]["ppl"] for r in wiki]
        check(f"WikiText-2 {mode} mean test PPL", round(mean(scores), 3), ppl)

    times = [read(f"dispatch-{s}")["times"] for s in SEEDS[:3]]
    for mode, ms in (("dense", 92.09), ("dense_partition", 84.37), ("suffix", 75.66),
                     ("partition", 70.31), ("stream", 70.00), ("fused", 70.18)):
        step = median(median(t[mode]["total"]) for t in times)
        check(f"{mode} median ms/update", round(step, 2), ms)


if __name__ == "__main__":
    tree()
    optimizer()
