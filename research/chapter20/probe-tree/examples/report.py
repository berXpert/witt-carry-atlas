"""Recompute the main tables from the recorded JSON. Standard library only."""
from collections import defaultdict
import json
from pathlib import Path
from statistics import mean, median

RESULTS = Path(__file__).resolve().parents[1]/"results"


def products():
    rows = defaultdict(list)
    for f in sorted(RESULTS.glob("products-*.json")):
        row = json.loads(f.read_text())
        assert row["groups"]==[2<<j for j in range(row["depth"])]
        for method,fit in row["fits"].items():
            rows[row["n"],method].append(dict(row,**fit,total=row["seconds"]+fit["seconds"]))
    print("Width / method / discovery probes / all Ax / adjoints / max rel err / setup s / MiB / matvec ms")
    for (n,method),block in sorted(rows.items()):
        assert [r["seed"] for r in block]==[35,58,81]
        print(n,method,[r["discovery"] for r in block],
              [r["discovery"]+r["fit_forward"]+r["validation"] for r in block],
              [r["fit_adjoint"] for r in block],
              "%.3g"%max(max(r["relative_errors"]) for r in block),
              "%.4f"%median(r["total"] for r in block),
              "%.3f"%(median(r["storage"] for r in block)/2**20),
              "%.4f"%median(r["ms"] for r in block))
    print("Width / hidden mixed ranks / all Ax / max rel err (compact) / setup s / MiB / matvec ms")
    for f in sorted(RESULTS.glob("blind-*.json"),key=lambda f:int(f.stem.split("-")[-1])):
        block = json.loads(f.read_text())
        assert len(block)==3 and all(sum(r["calls"])==r["products"] for r in block)
        print(block[0]["n"],"mixed",[r["products"] for r in block],
              "%.3g"%max(r["max_err"] for r in block),
              "%.4f"%median(r["seconds"] for r in block),
              "%.3f"%(median(r["compact_bytes"] for r in block)/2**20),
              "%.4f"%median(r["matvec_ms"] for r in block))


def language():
    data = json.loads((RESULTS/"speed.json").read_text())
    rows = defaultdict(list)
    for row in data["rows"]:
        rows[row["name"],row["device"]].append(row)
    print("Model / engine / mean test PPL / ms for batch 1, batch 16 and 32 decoded / max logit error / changed IDs")
    for (name,device),block in rows.items():
        assert [r["seed"] for r in block]==[35,58,81]
        print(name,device,"%.4f"%mean(r["test"]["ppl"] for r in block),
              *("%.3f"%median(r[task]["median"] for r in block)
                for task in ("forward1","forward16","generate32")),
              "%.3g"%max(r["max_abs"] for r in block),
              sum(r["different_ids"] for r in block))


if __name__=="__main__":
    products()
    language()
