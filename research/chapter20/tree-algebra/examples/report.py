"""Summarize raw records with the standard library."""
import json
from pathlib import Path
from statistics import mean,median

ROOT = Path(__file__).resolve().parents[1]/"results"


def load(prefix):
    rows = [json.loads((ROOT/f"{prefix}-{s}.json").read_text()) for s in (35,58,81)]
    assert [r["seed"] for r in rows]==[35,58,81]
    return rows


def summary(rows,keys):
    for key in keys.split():
        values = [r[key] for r in rows]
        if isinstance(values[0],list):
            print(key,"worst",max(map(max,values)))
        else:
            print(key,round(median(values)/(2**20 if key.endswith("bytes") else 1),8))


def main():
    print("Sizes in MiB, times in seconds unless suffixed ms")
    for n in (65536,1048576):
        rows = load(f"wide-float32-{n}")
        assert all(r["bound"]<r["shift"] for r in rows)
        print("Solve",n,[r["probes"] for r in rows])
        summary(rows,"discovery prep setup packed_bytes tree_bytes solver_bytes previous_ms solve_ms residuals solution_errors product_errors")
    for n in (4096,65536,1048576):
        rows = load(f"compiled-{n}")
        print("Two operators",n)
        print("median total discovery",median(sum(r["discovery"]) for r in rows))
        summary(rows,"previous_ms lazy_ms local_s local_ms local_bytes local_errors diagonal_s build_s bytes ms errors inverse_s inverse_ms inverse_bytes inverse_residuals invdiag_s")
        print("max diagonal differences",*(max(r[k] for r in rows) for k in ("diag_max_abs","invdiag_max_abs")))
        print("peak MiB",max(r["peak_mib"] for r in rows))
        for k in rows[0]["reductions"]:
            print("rank",k)
            summary([r["reductions"][k] for r in rows],"bytes frobenius heldout ms")
    for n in (256,1024,2048,4096):
        r = json.loads((ROOT/f"dense-{n}.json").read_text())
        print("Dense control",n,"discovery ms",sum(r["discovery"])*1000)
        print({k:round(v["ms"],5) for k,v in r["record"].items()})
    rows = load("nano")
    print("nanochat / mean validation / mean test / parameters / median ms")
    for arm in ("dense900","immediate","dense","fitted"):
        print(arm,*(round(mean(r[arm][k] for r in rows),5) for k in ("valid","test","params")),
              round(median(r[arm]["batch16_ms"] for r in rows),4))
    from examples.observe_report import report
    report()


if __name__=="__main__":
    main()
