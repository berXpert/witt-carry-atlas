"""Read the stored paired dense MLP trials using the standard library only."""
import json
from pathlib import Path
from statistics import mean,median

ROOT = Path(__file__).resolve().parents[1]/"results"
SEEDS = (35,58,81,104,127,150)


def report():
    controls = json.loads((ROOT/"homogeneous-history.json").read_text())
    assert tuple(r["seed"] for r in controls)==SEEDS
    for mode in ("dense","sensitivity","alignment","weights","shuffled"):
        rows = controls if mode=="dense" else [
            json.loads((ROOT/f"homogeneous-{mode}-{s}.json").read_text()) for s in SEEDS]
        for base,row in zip(controls,rows):
            assert row["mode"]==mode
            for key in ("seed","corpus","revision"):
                assert row[key]==base[key]
            assert row["train"]["windows"]==base["train"]["windows"]
            assert row["final"]["params"]==base["final"]["params"]==1819522
            if mode!="dense":
                assert row["relative"]<1e-5 and row["count"]==3072 and row["degree"]==2
                assert row["batches"]==(0 if mode=="weights" else 8)
                if mode=="shuffled":
                    ref = json.loads((ROOT/f"homogeneous-alignment-{row['seed']}.json").read_text())
                    assert row["quantiles"]==ref["quantiles"] and row["selected_score"]==ref["after"]
                elif mode=="alignment":
                    assert row["after"]>=row["before"]
                else:
                    assert row["after"]<=row["before"]
        print(mode)
        for group in (slice(3),slice(3,None),slice(None)):
            vals = rows[group]
            deltas = [r["final"]["test"]-c["final"]["test"] for r,c in zip(vals,controls[group])]
            print("valid, test, mean paired change, wins",
                  *(round(mean(r["final"][k] for r in vals),6) for k in ("valid","test")),
                  round(mean(deltas),6),sum(d<0 for d in deltas),"/",len(vals))
        print("deltas",*(round(r["final"]["test"]-c["final"]["test"],6) for r,c in zip(rows,controls)))
        if mode!="dense":
            print("max rel",max(r["relative"] for r in rows),"max abs",max(r["max_abs"] for r in rows))
            if mode=="shuffled":
                print("setup seconds median",median(r["setup_s"] for r in rows))
                continue
            print("mean before/after",mean(r["before"] for r in rows),mean(r["after"] for r in rows))
            print("setup seconds median",median(r["setup_s"] for r in rows))
            print("median unchanged",median(r["unchanged"] for r in rows))
            print("median ratios",median(r["after"]/r["before"] for r in rows))

    probe = json.loads((ROOT/"homogeneous-probe.json").read_text())
    for mode in ("dense","sensitivity","alignment","shuffled","weights"):
        records = [probe[str(s)][mode] for s in SEEDS]
        for r in records:
            assert len(r["loss"])==len(r["updated"])==8
            assert abs(mean(x-y for x,y in zip(r["loss"],r["updated"]))-r["gain"])<1e-12
        print("probe",mode,*(round(mean(r[k] for r in records),8) for k in
                              ("sensitivity","alignment","gain")),
              "wins",sum(r["gain"]>probe[str(s)]["dense"]["gain"] for r,s in zip(records,SEEDS)))


if __name__=="__main__":
    report()
