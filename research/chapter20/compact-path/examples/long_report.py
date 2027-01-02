"""Validate all large-run records and reproduce table values with standard Python."""
import argparse
from hashlib import sha256
import json
import math
from pathlib import Path
from statistics import mean,median,stdev

RESULTS = Path(__file__).resolve().parents[1]/"results"
SEEDS = (35,58,81)
SHA = "92d63d4e8bb4df75c3b71618f31ddde2378b2bcd"
TEXT = "b08601e04326c79dfdd32d625aee71d232d685c3"


def read(key):
    return json.loads((RESULTS/f"long-{key}.json").read_text())


def check_score(row,expected):
    assert row["params"]==expected
    for k in ("test","valid"):
        z = row[k]
        assert z["tokens"]==32768 and z["bytes"]>=z["tokens"]
        assert math.isclose(math.exp(z["nats"]/z["tokens"]),z["ppl"])
        assert math.isclose(z["nats"]/math.log(2)/z["bytes"],z["bpb"])


def count(plan):
    blocks = {str(i):0 for i in range(6)}
    assert len(plan["ranks"])==36 and plan["loss"]>=0
    for key,k in plan["ranks"].items():
        a,b,i,kind,name = key.split(".")
        assert a=="transformer" and b=="h" and 16<=k<=512 and k%16==0
        if kind=="attn":
            assert name in ("c_q","c_k","c_v","c_proj")
            width,total = 512,1024
        else:
            assert kind=="mlp" and name in ("c_fc","c_proj")
            width,total = (2048 if name=="c_fc" else 512),2560
        blocks[i] += width+total*k
    assert blocks==plan["per_block"] and sum(blocks.values())==plan["parameters"]
    return sum(blocks[str(i)] for i in range(2))/plan["parameters"]


def verify_seed(p,r,data):
    assert p["revision"]==r["revision"]==SHA
    assert p["digest"]==r["initial"] and p["windows"]==r["prefix"]
    assert p["tokenizer"]==r["tokenizer"]==data["tokenizer"]
    assert p["seed"]==r["seed"]
    assert (p["batch"],p["cut"],p["total"],p["peak_lr"])==(4,240,720,.0015)
    assert p["config"]==dict(n_layer=6,n_head=8,n_kv_head=8,n_embd=512,
                              sequence_len=128,vocab_size=1024,window_pattern="L")
    assert p["params"]==21496134
    assert len(p["loss"])==len(p["seconds"])==240
    assert all(math.isfinite(x) and x>0 for x in p["loss"]+p["seconds"])
    stats = r["stats"]
    assert stats["axes_shift"]<1e-5 and stats["axes"]["chosen"]=="axes"
    assert stats["axes"]["gradients"]==12
    assert stats["ceiling"]==6*12*512*512//2
    plan = stats["plan"]
    assert plan["parameters"]==stats["global_plan"]["parameters"]<=stats["ceiling"]
    assert min(plan["per_block"].values())>=stats["minimum"]
    assert stats["minimum"]==(0 if "global" in r["runs"] else math.ceil(plan["parameters"]/12))
    count(plan)
    count(stats["global_plan"])
    for arm,row in r["runs"].items():
        assert arm in ("dense","floor","global")
        assert len(row["loss"])==len(row["seconds"])==480
        assert set(map(int,row["panel"]))==set(range(240,721,120))
        assert all(math.isfinite(x) and x>0 for x in row["loss"]+row["seconds"]+list(row["panel"].values()))
        expected = p["params"]-(0 if arm=="dense" else 2*stats["ceiling"]-plan["parameters"])
        check_score(row["final"],expected)


def verify_data(data,seeds,suffix=False):
    import torch
    from examples.long_text import LongCorpus,SUMS
    c = LongCorpus()
    assert c.metadata==data
    vocab = Path("dist/long/vocab.json").read_bytes()
    assert sha256(vocab).hexdigest()==data["tokenizer"]
    for split,ids in c.streams.items():
        d = data["splits"][split]
        assert d["digest"]==sha256(ids.numpy().tobytes()).hexdigest()
        assert d["source"]==SUMS["validation" if split=="valid" else split]
        assert d["tokens"]==len(ids)
        assert d["bytes"]==int(c.byte_lengths[ids].sum())
        if split!="train":
            starts = c.starts(split)
            assert torch.all(starts[1:]-starts[:-1]>=64)
            n = sum(int(c.byte_lengths[t].sum()) for _,t in c.batches(split))
            for s in seeds:
                assert read(f"run-{s}")["runs"]["dense"]["final"][split]["bytes"]==n
    for s in seeds:
        g = torch.Generator().manual_seed(s+1000)
        r = read(f"run-{s}")
        for key,steps in (("prefix",240),("windows",480)):
            digest = sha256()
            for _ in range(steps):
                for v in c.batch(4,g):
                    digest.update(v.numpy().tobytes())
            assert digest.hexdigest()==r[key]
        if suffix:
            g = torch.Generator().manual_seed(s+20000)
            digest = sha256()
            for _ in range(8):
                for v in c.batch(4,g):
                    digest.update(v.numpy().tobytes())
            assert digest.hexdigest()==read(f"suffix-dense-{s}")["windows"]
    print("verified training windows and held-out byte counts",seeds)


def verify_suffix(seeds):
    for s in seeds:
        run = read(f"run-{s}")
        streams = []
        for k in ("dense","floor"):
            r = read(f"suffix-{k}-{s}")
            streams.append(r["windows"])
            assert r["seed"]==s and r["kind"]==k and len(r["trace"])==8
            assert r["checkpoint"]==run["runs"][k]["checkpoint"]
            ranks = run["stats"]["plan"]["ranks"]
            total = 512*1024
            for key,width in (("attn.c_proj",1024),("mlp.c_fc",2560),("mlp.c_proj",2560)):
                if k=="dense":
                    total += 512*(width-512)
                else:
                    total += width*ranks["transformer.h.5."+key]
            assert r["tail"]==total and r["saved_forward"]==total*4*63
            variants = {"full","naive"} if k=="dense" else {"full","naive","bias"}
            assert set(r["probe"])==variants
            for mode in sorted(variants):
                assert math.isfinite(r["probe"][mode]) and r["probe"][mode]>=0
                steps = [row[mode] for row in r["trace"]]
                assert all(set(row)=={"logits","loss","gradients","parameters","moments"}
                           and all(math.isfinite(x) and x>=0 for x in row.values()) for row in steps)
                first = next((j+1 for j,row in enumerate(steps) if max(row.values())>0),None)
                print(s,k,mode,"saved per forward",r["saved_forward"],
                      "first disagreement",first,"final relative gap",r["probe"][mode])
        assert streams[0]==streams[1]


def run(seeds,full=True):
    data = read("data")
    assert data["revision"]==TEXT and data["eval_windows"]==512 and data["span"]==64
    assert data["vocab"]==1024
    prefixes,pairs = [],[]
    arms = ("dense","floor","global") if full else ("dense","floor")
    for s in seeds:
        p,r = read(f"prefix-{s}"),read(f"run-{s}")
        verify_seed(p,r,data)
        assert set(r["runs"])=={"dense","floor"} and p["seed"]==s
        if full:
            g = read(f"global-{s}")
            verify_seed(p,g,data)
            assert g["stats"]["plan"]==r["stats"]["global_plan"]
            assert g["windows"]==r["windows"]
            assert set(g["runs"])=={"global"}
            r["runs"].update(g["runs"])
        prefixes.append(p)
        pairs.append(r)
    for split in ("valid","test"):
        assert len({q["runs"][k]["final"][split]["bytes"] for q in pairs for k in arms})==1
    print("seeds",seeds,"validation and test bytes",*(pairs[0]["runs"]["dense"]["final"][k]["bytes"]
                                                      for k in ("valid","test")))
    for name in arms:
        runs = [r["runs"][name] for r in pairs]
        finals = [r["final"] for r in runs]
        print(name,"params",*[x["params"] for x in finals])
        print("mean validation, test PPL and test bpb",
              *(round(mean(x[split][k] for x in finals),6)
                for split,k in (("valid","ppl"),("test","ppl"),("test","bpb"))))
        print("test",*[round(x["test"]["ppl"],5) for x in finals])
        print("mean panel",*[round(mean(x["panel"][str(j)] for x in runs),5)
                              for j in range(240,721,120)])
        delta = [x["test"]["ppl"]-r["runs"]["dense"]["final"]["test"]["ppl"]
                 for x,r in zip(finals,pairs)]
        print("test minus dense, paired SD, lower count",mean(delta),
              stdev(delta) if len(delta)>1 else "-",sum(d<0 for d in delta))
        print("mean absolute paired training CE gap to dense by 120-step section",
              *(round(mean(abs(x["loss"][j]-r["runs"]["dense"]["loss"][j])
                           for x,r in zip(runs,pairs) for j in range(i,i+120)),6)
                for i in range(0,480,120)))
        if name!="global":
            print("median of per-seed mean step ms and median of medians ms",
                  *(round(median(f(x["seconds"])*1000 for x in runs),4) for f in (mean,median)))
    print("first two blocks, global and floor",
          *[(round(count(x["stats"]["global_plan"]),5),round(count(x["stats"]["plan"]),5)) for x in pairs])
    print("initial relative shift, teacher and axes",
          *[(r["stats"]["teacher_shift"],r["stats"]["axes_shift"]) for r in pairs])
    print("parameter savings %",
          *[round(100*(1-r["runs"]["floor"]["final"]["params"]/p["params"]),5)
            for p,r in zip(prefixes,pairs)])
    print("projection mult-add savings %",
          *[round(100*(1-(r["stats"]["plan"]["parameters"]-6*9*512)/(6*12*512*512)),5)
            for r in pairs])
    print("setup median, fit and axes seconds",*(median(r["stats"][k] for r in pairs)
                                               for k in ("fit_s","axes_s")))
    print("step-only speedups",*[round(mean(r["runs"]["dense"]["seconds"])/
                                      mean(r["runs"]["floor"]["seconds"]),4) for r in pairs])
    for p,r in zip(prefixes,pairs):
        base = sum(p["seconds"])
        a = sum(r["runs"]["dense"]["seconds"])
        b = sum(r["runs"]["floor"]["seconds"])
        setup = r["stats"]["fit_s"]+r["stats"]["axes_s"]
        print(r["seed"],"prefix, dense tail, floor tail, fit+axes, two totals, step time saved %, total saved %",
              *(round(x,4) for x in (base,a,b,setup,base+a,base+b+setup,100*(a-b)/a,100*(a-b-setup)/(base+a))))
    return data


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",nargs="+",type=int,default=SEEDS)
    cli.add_argument("--paired-only",action="store_true")
    cli.add_argument("--verify-data",action="store_true")
    cli.add_argument("--suffix",action="store_true")
    args = cli.parse_args()
    data = run(args.seeds,not args.paired_only)
    if args.verify_data:
        verify_data(data,args.seeds,args.suffix)
    if args.suffix:
        verify_suffix(args.seeds)
