"""Pure standard library replay of the operator studies. Use with assertions."""
import json
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parents[1]/"results"
SEEDS = [35,58,81]


def read(name):
    return json.loads((ROOT/(name+".json")).read_text())


def times(rows):
    return {k:round(median(r["ms"][k] for r in rows),6) for k in rows[0]["ms"]}


def maxima(rows,key):
    return {k:max(sample[k] for r in rows for sample in r[key]) for k in rows[0][key][0]}


def main():
    base = read("baselines")
    for n in (256,1024,4096,65536,1048576):
        print("\nwidth",n)
        rows = [read(f"chain-{n}-{s}") for s in SEEDS]
        assert all(set(r["ranks"])=={1} and r["n"]==n for r in rows)
        print("ordered ms",times(rows))
        print("max error or commutator",maxima(rows,"errors"))
        assert maxima(rows,"errors")["chain"]<1e-5
        print("setup seconds",median(sum(x["seconds"] for x in r["acquisition"]) for r in rows),
              {k:median(r[k] for r in rows) for k in ["fit_s","build2_s","build8_s","buildsolve_s","prior_factor_s"]})
        print("ordered peak MiB",max(r["peak_mib"] for r in rows))
        controls = [r for r in base if r["n"]==n]
        assert [r["seed"] for r in controls]==SEEDS
        print("controls ms",times(controls))
        print("controls worst",{k:max(r["worst"][k] for r in controls) for k in controls[0]["worst"]})
        print("dense build seconds",{k:median(r["dense_build_s"][k] for r in controls)
                                    for k in controls[0]["dense_build_s"]})
        if n<4096:
            continue
        rows = [read(f"shuffled-{n}-{s}") for s in SEEDS]
        for r in rows:
            assert all(d["groups_exact"] and d["probes"]==d["levels"]+13 for d in r["discovery"])
            assert r["compiled_bytes"]==67*n-24
        print("shuffled ms",times(rows),"worst",maxima(rows,"errors"))
        assert maxima(rows,"errors")["compiled"]<1e-5
        acquisition = [sum(d["seconds"] for d in r["discovery"]) for r in rows]
        setup = [a+r["compile_s"] for a,r in zip(acquisition,rows)]
        print("acquire, compile, total seconds",median(acquisition),median(r["compile_s"] for r in rows),median(setup))
        print("break-even against hoisted",median(1000*s/(r["ms"]["hoisted"]-r["ms"]["shared"])
                                                 for s,r in zip(setup,controls)))
        print("shuffled peak MiB",max(r["peak_mib"] for r in rows))

    rows = [read("controls-"+str(s)) for s in SEEDS]
    print("\nprior controls (rank cap, pair error)")
    for k in rows[0]["prior"]:
        print(k,median(r["prior"][k]["pair"] for r in rows))
    print("coupled worst chain",*[max(r["coupled"][j]["chain"] for r in rows) for j in range(2)])
    for eps in rows[0]["perturbations"]:
        trial = [r["perturbations"][eps] for r in rows]
        print(eps,"median fit",median(x for t in trial for x in t["loss"]),
              "median steps",*[median(t["steps"][k] for t in trial) for k in ("2","8","32")])
    for key in rows[0]["planner"]:
        selections = [r["planner"][key]["choices"] for r in rows]
        print(key,[[z["name"] for z in trial] for trial in selections])
        assert all(z["error"]<=z["rtol"] for trial in selections for z in trial)


if __name__=="__main__":
    main()
