"""Check shared data streams, payloads and prior controls from stored JSON only."""
from pathlib import Path
from statistics import mean,median
import argparse
import json


ROOT = Path(__file__).resolve().parents[1]/"results"
SEEDS = (35,58,81)
MODES = ("dense","half","quarter","half-unit","half-iid","narrow136","narrow96")


def read(path):
    return json.loads(path.read_text())


def archive(folder):
    rows = []
    for s in SEEDS:
        row = read(folder/f"scale-prefix-{s}.json")
        row["runs"] = {}
        for mode in ("dense","balanced","balancedquarter"):
            trial = read(folder/f"scale-{mode}-{s}.json")
            for key in ("seed","corpus","revision"):
                assert trial[key]==row[key]
            assert trial["cut"]==900
            row["runs"][mode] = {k:trial[k] for k in ("train","final")}
        rows.append(row)
    (ROOT/"scratch-history.json").write_text(json.dumps(rows,indent=2)+"\n")


def stats(rows):
    return [round(mean(r["final"][key] for r in rows),6) for key in ("valid","test")]


def report():
    history = read(ROOT/"scratch-history.json")
    assert [r["seed"] for r in history]==list(SEEDS)
    for mode in history[0]["runs"]:
        rows = [r["runs"][mode] for r in history]
        print("previous",mode,*stats(rows),[round(r["final"]["test"],5) for r in rows])
    for mode in MODES:
        rows = [read(ROOT/f"scratch-{mode}-{s}.json") for s in SEEDS]
        control = {"dense":"dense","quarter":"balancedquarter"}.get(mode,"balanced")
        for r,h in zip(rows,history):
            assert r["mode"]==mode
            for k in ("seed","corpus","revision"):
                assert r[k]==h[k]
            width = {"narrow136":136,"narrow96":96}.get(mode,192)
            assert r["config"]==dict(h["config"],n_embd=width)
            base = h["runs"][control]
            assert r["prefix"]["windows"]==h["prefix"]["windows"]
            assert r["train"]["windows"]==base["train"]["windows"]
            assert len(r["prefix"]["trace"])==9 and len(r["train"]["trace"])==3
            if width==192:
                assert r["final"]["params"]==base["final"]["params"]
            else:
                assert not r["ranks"] and r["final"]["params"]==48*width**2+260*width+130
            if mode=="dense":
                for k in ("valid","test"):
                    assert abs(r["final"][k]-base["final"][k])<1e-5
            elif width==192:
                assert len(r["ranks"])==24 and r["ranks"]==rows[0]["ranks"]
                if mode.startswith("half-"):
                    assert r["ranks"]==read(ROOT/f"scratch-half-{r['seed']}.json")["ranks"]
            b = r["state_bytes"]
            assert b["model"]==b["grad"]==4*r["final"]["params"]
            assert b["adam"]>=2*b["model"]
            assert b==rows[0]["state_bytes"]
        print(mode,rows[0]["final"]["params"],*stats(rows),[round(r["final"]["test"],5) for r in rows])
        print("median init and train seconds",*(round(median(r[k] for r in rows),4)
              for k in ("init_seconds","train_seconds")))
        print("trainable + gradient + Adam MiB",round(sum(b[k] for k in ("model","grad","adam"))/2**20,4),
              "RSS median / max MiB",*(round(fn(r["peak_mib"] for r in rows),2) for fn in (median,max)))
    speed = read(ROOT/"scratch-speed.json")
    assert [r["seed"] for r in speed]==list(SEEDS)
    for r,h in zip(speed,history):
        assert r["revision"]==h["revision"] and r["corpus"]==h["corpus"]
        for times in r["ms"].values():
            assert all(len(v)==len(times)*4 for v in times.values())
    for key in ("forward","step"):
        for mode in speed[0]["ms"][key]:
            times = [median(r["ms"][key][mode]) for r in speed]
            print(key,mode,round(median(times),4),"ms",list(map(lambda t:round(t,4),times)))


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--archive",type=Path,help="extract controls from the earlier results directory")
    folder = cli.parse_args().archive
    if folder:
        archive(folder)
    else:
        report()
