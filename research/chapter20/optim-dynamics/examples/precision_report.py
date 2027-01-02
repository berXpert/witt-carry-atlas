"""Audit integer training evidence from JSON only, without PyTorch."""
import argparse
import json
import math
from pathlib import Path
from statistics import mean,median

ROOT = Path(__file__).resolve().parents[1]/"results"
SEEDS = (35,58,81,104,127,150)
MODES = {"eight":("8",120),"four":("4",120),"late":("4",300)}


def read(name):
    return json.loads((ROOT/(name+".json")).read_text())


def record(key,s):
    r = read(f"precision-{key}-{s}")
    assert r["seed"]==s
    if key!="distance":
        assert r["backend"]=="arm64-dotprod"
    return r


def score(r):
    values = []
    for split,tokens,size in (("valid",24448,55647),("test",24832,55600)):
        a = r[split]
        assert a["tokens"]==tokens and a["bytes"]==size
        assert math.isclose(math.exp(a["nats"]/tokens),a["ppl"],rel_tol=1e-12)
        assert math.isclose(a["nats"]/size/math.log(2),a["bpb"],rel_tol=1e-12)
        values.append(a["ppl"])
    return (*values,r["test"]["bpb"])


def rmse(a,b):
    return math.sqrt(mean((x-y)**2 for x,y in zip(a,b)))


def replay(seeds,distance=True):
    refs = read("previous")["rows"]
    table,disp,angle,loss,matched,volume = {},{},{},{},{},{}
    for s in seeds:
        ctl = record("control",s)
        ref = refs[str(s)]
        assert ctl["commit"]=="0d2c21e8ae8c2739e0c85adb855113f8c98002bc"
        assert ctl["reference"]==ref["block_digest"]
        assert ctl["windows"]==ref["windows"] and len(ctl["losses"])==240
        assert ctl["losses"][39::40]==ref["trace"]
        for key in ("dense","block"):
            table.setdefault(key,[]).append(score(ref[key]))
        for bits,control in ctl["controls"].items():
            volume.setdefault(bits,[]).append(control["bytes"])
            for method in ("direct","calibrated"):
                table.setdefault(method+bits,[]).append(score(control[method]))
        if distance:
            drift = record("distance",s)
            assert drift["reference"]==ctl["reference"] and drift["norm"]>0
        for name,(b,cut) in MODES.items():
            a = record(name,s)
            assert a["mode"]==name and a["start_integer"]==cut
            assert a["hidden_bits"]==8 and a["weight_bits"]==int(b)
            assert a["optimizer_dtypes"]==["torch.float32"]
            assert a["initial"]==ctl["initial"] and a["windows"]==ctl["windows"]
            assert a["digest"]!=ctl["reference"]
            assert a["master"]["params"]==ref["block"]["params"]
            assert len(a["steps_s"])==len(a["losses"])==240
            assert all(t>0 for t in a["steps_s"]) and a["train_s"]>=sum(a["steps_s"])
            gap = next(i for i,(x,y) in enumerate(zip(a["losses"],ctl["losses"])) if x!=y)
            assert gap==cut-120
            table.setdefault(name+"-master",[]).append(score(a["master"]))
            table.setdefault(name,[]).append(score(a["packed"][b]))
            loss.setdefault(name,[]).append(rmse(a["losses"],ctl["losses"]))
            matched.setdefault(name,[]).append(rmse(a["losses"][-60:],ctl["losses"][-60:]))
            if distance:
                d = drift["modes"][name]
                assert d["digest"]==a["digest"] and d["norm"]>0 and d["distance"]>0
                r = drift["norm"]
                assert math.isclose(d["distance"]**2,d["norm"]**2+r*r-2*d["dot"],rel_tol=1e-9)
                disp.setdefault(name,[]).append(d["distance"]/r)
                angle.setdefault(name,[]).append(d["dot"]/(d["norm"]*r))
    print("seeds",seeds,"packed bytes",{k:round(mean(v)) for k,v in volume.items()})
    print("mode, average valid PPL / test PPL / test bpb, individual test PPL")
    for name,scores in table.items():
        print(name,*(round(mean(v),6) for v in zip(*scores)),[round(a[1],4) for a in scores])
    for name,(b,_) in MODES.items():
        print(name,"training loss RMSE all / last 60",round(mean(loss[name]),6),round(mean(matched[name]),6))
        if distance:
            print(name,"endpoint displacement",round(mean(disp[name]),6),
                  "cosine",round(mean(angle[name]),6),[round(v,4) for v in disp[name]])
        for base in ("direct"+b,"calibrated"+b,"block"):
            gaps = [a[1]-z[1] for a,z in zip(table[name],table[base])]
            print(name,"vs",base,round(mean(gaps),6),"wins",sum(d<0 for d in gaps))
    for name,base in (("late","four"),("calibrated4","direct4"),("late","late-master"),
                      ("four","four-master"),("late","direct4"),("eight","direct8")):
        gaps = [a[1]-b[1] for a,b in zip(table[name],table[base])]
        print(name,"minus",base,"mean",round(mean(gaps),6),
              "wins",sum(d<0 for d in gaps),"paired",[round(d,4) for d in gaps])
    if distance:
        print("late closer than four",sum(a<b for a,b in zip(disp["late"],disp["four"])))


def work(seeds):
    records = read("previous")["rows"]
    sums = []
    for s in seeds:
        ref = records[str(s)]
        down = up = bias = 0
        for key,r in ref["ranks"].items():
            i = 1536 if key.endswith(".mlp.c_proj") else 384
            o = 1536 if key.endswith(".mlp.c_fc") else 384
            down += i*r
            up += o*r
            bias += o
            assert not r%16
        assert down+up+bias==ref["selected"]
        forward = 508*(down+up)
        head = 508*384*1024
        sums.append((3*(head+forward),forward,3*head+2*forward+508*down,508*down))
    print("ordinary FP32 / integer / remaining FP32 / recomputed FP32 MACs",
          [round(mean(col)) for col in zip(*sums)])


def weights(seeds):
    total = changed = layers = higher = lower = 0
    norms = {"direct":[],"calibrated":[]}
    for s in seeds:
        r = read(f"precision-error-{s}")
        assert r["seed"]==s and r["weight_bits"]==4
        ranks = read("previous")["rows"][str(s)]["ranks"]
        assert set(r["layers"])==set(ranks) and len(ranks)==36
        for key,row in r["layers"].items():
            assert row["rank"]==ranks[key] and 0<=row["changed"]<=row["rank"]
            assert math.isclose(row["norm"],row["calibrated_norm"],rel_tol=1e-10)
            assert row["norm"]>0 and min(row["direct"],row["calibrated"])>=0
            if not row["changed"]:
                assert row["direct"]==row["calibrated"]
            total += row["rank"]
            changed += row["changed"]
            higher += row["direct"]<row["calibrated"]
            lower += row["direct"]>row["calibrated"]
            layers += 1
        for name in norms:
            top = sum(row[name]**2 for row in r["layers"].values())
            bottom = sum(row["norm"]**2 for row in r["layers"].values())
            norms[name].append(math.sqrt(top/bottom))
    print("rescaled channels",changed,"of",total,"higher / lower / total",higher,lower,layers)
    for name,v in norms.items():
        print(name,"relative weight error",round(mean(v),6),[round(x,5) for x in v])


def speed(seeds,reverse=False):
    timings = {}
    for s in seeds:
        row = record("reverse" if reverse else "speed",s)
        if reverse:
            base = record("speed",s)
            assert row["losses"]==base["losses"] and row["digests"]==base["digests"]
        assert row["digests"]["compact"]==row["digests"]["full"]
        assert set(row["update_ms"])=={"compact","dense","full","eight","four"}
        for mode,times in row["update_ms"].items():
            assert len(times)==20 and all(math.isfinite(t) and t>0 for t in times)
            if mode!="dense":
                key = mode if mode in MODES else "control"
                assert row["losses"][mode]==record(key,s)["losses"][:25]
            timings.setdefault(mode,[]).append(median(times))
    print("reverse order" if reverse else "first order")
    for name,t in timings.items():
        print(name,"median update ms",round(median(t),4),[round(v,3) for v in t])
    typical = {k:median(t) for k,t in timings.items()}
    for name in ("eight","four"):
        print(name,"update time / FP32 compact",round(typical[name]/typical["compact"],4))
    print("late projected ratio",round(.75+.25*typical["four"]/typical["compact"],4))


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",nargs="+",type=int,default=SEEDS)
    cli.add_argument("--skip-distance",action="store_true")
    cli.add_argument("--skip-speed",action="store_true")
    cli.add_argument("--skip-weights",action="store_true")
    args = cli.parse_args()
    replay(args.seeds,not args.skip_distance)
    work(args.seeds)
    if not args.skip_weights:
        weights(args.seeds)
    if not args.skip_speed:
        speed(args.seeds[:3])
        speed(args.seeds[:3],True)
