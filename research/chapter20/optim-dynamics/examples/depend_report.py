"""Check the archived dependency records and print the comparison tables."""
import argparse
import json
from math import isfinite
from pathlib import Path
from statistics import median
from hashlib import sha256

ROOT = Path(__file__).resolve().parents[1]
SEEDS = (35,58,81)
CASES = dict(suffix=(128,list(range(63,127))), scattered=(128,list(range(0,127,18))),
             early=(128,list(range(7,64,8))), narrow=(4,[126]), islands=(2,[30,78,126]))
SHA = "92d63d4e8bb4df75c3b71618f31ddde2378b2bcd"


def read(name):
    return json.loads((ROOT / "results" / (name+".json")).read_text())


def expected(kind, meta):
    blocks = []
    for i in range(6):
        def weight(name):
            side = 4 if name.startswith("mlp") else 1
            if kind == "dense":
                return 384*384*side
            return 384*(1+side)*meta["ranks"][f"transformer.h.{i}.{name}"]
        blocks.append(dict(kv=weight("attn.c_k")+weight("attn.c_v"), q=weight("attn.c_q"),
                           tail=weight("attn.c_proj")+weight("mlp.c_proj")+weight("mlp.c_fc")))
    return dict(blocks=blocks, head=384*1024)


def costs(w, row):
    q = w["head"]
    n = list(map(len,row["layers"]))
    full = 127*(sum(sum(b.values()) for b in w["blocks"])+q)
    prior = full-min(row["positions"])*(w["blocks"][-1]["tail"]+q)
    auto = n[-1]*q
    for i,b in enumerate(w["blocks"]):
        auto += n[i]*b["kv"] + n[i+1]*(b["q"]+b["tail"])
    assert 0 < auto <= prior <= full
    return full,prior,auto


def check(r):
    for case,(width,p) in CASES.items():
        row = r["cases"][case]
        assert row["positions"]==p and row["windows"]==[width]*6
        assert isfinite(row["seconds"]) and row["seconds"]>0
        expected_rows = [set(p)]
        for w in reversed(row["windows"]):
            needed = expected_rows[0]
            prior = {x for x in range(127) if any(0<=q-x<=w for q in needed)}
            expected_rows.insert(0,prior | needed)
        assert row["layers"]==[sorted(x) for x in expected_rows]
        live = expected_rows[0]
        assert row["embeddings"]==sorted(live | {x-1 for x in live if x})
        costs(r["weights"],row)
        methods = {"full","suffix","auto"} | ({"crop"} if case=="early" else set())
        assert len(row["steps"])==12
        for j,t in enumerate(row["steps"]):
            assert set(t)==methods
            for k,d in t.items():
                assert all(isfinite(x) and x>=0 for x in d.values())
                assert min(d["loss"],d["seconds"])>0
                if k!="full" and j in (0,11):
                    assert set(d)=={"seconds","loss","logits","grad","parameters"}
                    if j==0:
                        assert d["logits"]<1e-4 and d["grad"]<1e-4
        for name in ("probe_relative","probe_loss"):
            assert set(row[name])==methods
            assert all(isfinite(x) and x>=0 for x in row[name].values())
        assert row["probe_relative"]["full"]==0


def verify(records,old):
    import torch
    from examples import large as lm
    from examples.model import reload_model
    from examples.starts import digest
    torch.set_num_threads(1)
    c = lm.corpus()
    for seed in SEEDS:
        g = torch.Generator().manual_seed(seed+31000)
        stream = sha256()
        for _ in range(13):
            x,y = c.batch(4,g)
            stream.update(x.numpy().tobytes())
            stream.update(torch.cat([x[:,1:64],y],1).numpy().tobytes())
        for kind,name in (("dense","large-prefix"), ("floor","start")):
            r = records[seed,kind]
            path = ROOT / f"dist/{name}-{seed}.pt"
            if kind=="dense":
                assert sha256(path.read_bytes()).hexdigest()==old[str(seed)]["initial_sha256"]
            m,tok = reload_model(path)
            assert tok==r["tokenizer"]==c.metadata["tokenizer"]
            assert digest(m)==r["checkpoint"] and r["windows"]==stream.hexdigest()


def table(records):
    print("| Model | Case | Full ms | Suffix ms | Cropped suffix ms | Rows ms | Full / rows | Suffix / rows | Projection work saved |")
    print("|---|---|---:|---:|---:|---:|---:|---:|---:|")
    for kind in ("dense","floor"):
        runs = [records[s,kind] for s in SEEDS]
        for case in CASES:
            cases = [r["cases"][case] for r in runs]
            def times(k):
                return [1000*median(x[k]["seconds"] for x in c["steps"][3:]) for c in cases]
            f,s,a = map(times,("full","suffix","auto"))
            speed = lambda t: median(x/y for x,y in zip(t,a))
            crop = f"{median(times('crop')):.2f}" if case=="early" else "—"
            work = [costs(r["weights"],c) for r,c in zip(runs,cases)]
            save = median(100*(1-w[2]/w[0]) for w in work)
            print(f"| {kind} | {case} | {median(f):.2f} | {median(s):.2f} | {crop} | {median(a):.2f} | "
                  f"{speed(f):.2f}× | {speed(s):.2f}× | {save:.2f}% |")
    allcases = [c for r in records.values() for c in r["cases"].values()]
    print("plan ms median, max", *(f(1000*c["seconds"] for c in allcases) for f in (median,max)))
    for k in ("auto","suffix","crop"):
        rows = [c for c in allcases if k in c["probe_relative"]]
        print(k, "cases",len(rows), "changed parameters at 12",sum(c["steps"][-1][k]["parameters"]>0 for c in rows),
              "largest final relative logit gap",max(c["probe_relative"][k] for c in rows),
              "largest absolute probe loss gap",max(abs(c["probe_loss"][k]-c["probe_loss"]["full"]) for c in rows))
        print("first logits, gradient, last parameter maxima",
              *(max(c["steps"][j][k][key] for c in rows) for j,key in ((0,"logits"),(0,"grad"),(-1,"parameters"))))
        for case in CASES:
            rr = [r["cases"][case] for r in records.values() if k in r["cases"][case]["probe_relative"]]
            if rr:
                print(case, "max relative gap",max(c["probe_relative"][k] for c in rr))


def check_round(records):
    report = read("depend-round")
    assert report["revision"]==SHA
    rows = report["records"]
    assert len(rows)==len({(r["seed"],r["kind"],r["width"]) for r in rows})==12
    spans = (1,2,3,4,5,6,7,8,16,32,64,96,127)
    for r in rows:
        rec = records[r["seed"],r["kind"]]
        assert r["checkpoint"]==rec["checkpoint"] and r["windows"]==rec["windows"]
        assert r["width"] in (128,4) and set(r["spans"])==set(map(str,spans))
        for s,d in r["spans"].items():
            assert 0<=d["logits"]<1e-4 and 0<=d["grad"]<1e-4
            assert (d["grad"]==0)==(d["gradients"]==0)==(d["worst"] is None)
            if s=="127":
                assert d["grad"]==d["logits"]==0
    for kind in ("dense","floor"):
        for width in (128,4):
            subset = [r for r in rows if r["kind"]==kind and r["width"]==width]
            print(kind, width, "failures per span",
                  {s:sum(max(r["spans"][str(s)][k] for k in ("grad","logits"))>0 for r in subset) for s in spans})


def check_confirmation(records):
    report = read("depend-confirm")
    assert report["revision"]==SHA
    rows = report["rows"]
    assert len(rows)==6 and {(r["seed"],r["width"]) for r in rows}=={
        (s,w) for s in SEEDS for w in (128,4)}
    for r in rows:
        assert r["windows"]==records[r["seed"],"floor"]["windows"]
        assert len(r["trace"])==12
        assert r["span"] in (1,2,4,8,16,32,64,127) and 0<r["fit_s"]<float("inf")
        for row in r["trace"]:
            assert set(row)=={"logits","parameters","gradients","exp_avg","exp_avg_sq","step"}
            assert all(type(v)==bool for v in row.values())
        assert r["trace"][-1]["parameters"]==(r["full"]==r["calibrated"])
    print("spans", [r["span"] for r in rows], "median setup s",median(r["fit_s"] for r in rows),
          "all checks matched",sum(all(all(item.values()) for item in r["trace"]) for r in rows))


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--verify",action="store_true",help="verify exact model and token streams locally")
    args = cli.parse_args()
    old = read("previous")["rows"]
    records = {}
    for seed in SEEDS:
        meta = old[str(seed)]
        for kind in ("dense","floor"):
            r = records[seed,kind] = read(f"depend-{kind}-{seed}")
            assert r["revision"]==SHA and r["kind"]==kind and r["seed"]==seed
            assert (r["length"],r["batch"],r["warm"],r["steps"])==(127,4,3,12)
            assert r["tokenizer"]==meta["tokenizer"] and r["weights"]==expected(kind,meta)
            if kind=="floor":
                assert records[seed,"dense"]["windows"]==r["windows"]
            assert set(r["cases"])==set(CASES)
            check(r)
    table(records)
    check_round(records)
    check_confirmation(records)
    if args.verify:
        verify(records,old)
        print("Verified model digests and all training and probe windows.")
