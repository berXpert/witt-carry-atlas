"""Repeat the early half-budget intervention on three previously unused seeds."""
import json
from pathlib import Path
from statistics import mean


def check(seeds):
    def read(mode,s):
        path = Path(__file__).resolve().parents[1]/f"results/scale-{mode}-{s}.json"
        return json.loads(path.read_text())
    rows = []
    for s in seeds:
        p,base,dense,fit = (read(mode,s) for mode in ("prefix","dense","dense-300","balanced-300"))
        for row in (base,dense,fit):
            assert row["revision"]==p["revision"] and row["corpus"]==p["corpus"]
            assert row["seed"]==p["seed"]==s
            assert row["train"]["windows"]==base["train"]["windows"]
            assert len(row["train"]["trace"])==3
        assert fit["cut"]==dense["cut"]==300 and base["cut"]==900
        for row in (fit,dense):
            assert row["middle_train"]["windows"]==p["prefix"]["windows"]
            assert len(row["middle_train"]["trace"])==6
        assert fit["balance"]["relative"]<1e-5
        assert fit["intervention"]["method"]=="fisher"
        assert fit["final"]["params"]==934018
        assert base["final"]["params"]==dense["final"]["params"]==1819522
        vals = [r["final"][k] for k in ("valid","test") for r in (base,dense,fit)]
        print(s,*(round(v,5) for v in vals),"paired delta",round(vals[5]-vals[4],5))
        rows.append(vals)
    avg = list(map(mean,zip(*rows)))
    print("means",*(round(v,5) for v in avg),"paired percent",round(100*(avg[5]/avg[4]-1),4))


if __name__=="__main__":
    print("Validation then test, in order dense, dense with restart at 300, balanced transfer at 300")
    check([35,58,81])
    check([104,127,150])
