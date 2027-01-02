"""Rebuild cost frontiers from stored timings without fitting operators again."""
from pathlib import Path
import json

import torch
from wittplan.planner import Catalog,Record


def main():
    data = json.loads((Path(__file__).resolve().parents[1]/"results/planner.json").read_text())
    print("Cold-start transitions in batches, fixed-state accuracy and no byte limit")
    for row in data["data"]:
        n = row["n"]
        for run in row["runs"]:
            records = tuple(Record(**r) for r in run["records"])
            # Only the measured lines are needed. These placeholders never run.
            operators = {r.name:None for r in records}
            table = Catalog(records,run["batch"],run["search_s"],operators,n,torch.float32)
            ordinary = table.frontier()
            tolerance = {"nearly":.002,"product":.045}.get(row["kind"])
            loose = table.frontier(rtol=tolerance) if tolerance else ()
            print(row["kind"],n,row["seed"],run["batch"],ordinary,loose)
            for d in run["choices"]:
                try:
                    selection = table.choose(calls=d["calls"],rtol=d["rtol"],max_bytes=d["cap"])
                except ValueError:
                    assert d["pick"] is None
                    continue
                assert selection.name==d["pick"]
                frontier = table.frontier(rtol=d["rtol"],max_bytes=d["cap"])
                assert [name for count,name in frontier if count<=d["calls"]][-1]==d["pick"]


if __name__=="__main__":
    main()
