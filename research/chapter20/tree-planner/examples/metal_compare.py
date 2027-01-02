"""Optional benchmark of complete nanochat forwards with synchronized timings."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import platform
from statistics import median
from time import perf_counter

import torch
from wittrank import Corpus
from wittplan.metal import metal_available,prepare_nanochat


ROOT = Path(__file__).resolve().parents[1]
FAMILIES = ["nano","scale-dense","scale-fit","scale-quarter","scale-eighth",
            "scale-balanced","scale-balancedquarter","scale-balancedeighth"]


def payload(model):
    return sum(x.numel()*x.element_size() for x in model.state_dict().values())


@torch.no_grad()
def run(family,seed):
    from examples.scale_model import reload_model,REVISION,inputs
    source = ROOT/f"dist/{family}-{seed}.pt"
    model,alphabet = reload_model(source)
    corpus = Corpus(ROOT/"dist/shakespeare.txt")
    assert corpus.alphabet==alphabet
    variants = {}
    preparation = {}
    for key in ("cpu","mps","metal","prefill"):
        start = perf_counter()
        variants[key] = prepare_nanochat(model,backend=key)
        torch.mps.synchronize()
        preparation[key] = (perf_counter()-start)*1000
    row = dict(seed=seed,family=family,revision=REVISION,corpus=corpus.sha256,
               checkpoint=sha256(source.read_bytes()).hexdigest(),config=vars(model.config),
               torch=str(torch.__version__),machine=platform.machine(),os=platform.mac_ver()[0],
               preparation_ms=preparation,sizes={k:payload(m) for k,m in variants.items()},runs={})
    for count in (1,16,64):
        x,y,_ = corpus.batch(count,torch.Generator().manual_seed(42))
        ids = inputs(x,y).contiguous()
        # Device transfer precedes timing. Every invocation returns all logits.
        data = {"cpu":ids,"mps":ids.to("mps")}
        ref = model(ids)
        details = {}
        for name,m in variants.items():
            z = data["cpu" if name=="cpu" else "mps"]
            result = m(z).cpu()
            torch.testing.assert_close(result,ref,atol=1.e-4,rtol=1.e-5)
            details[name] = dict(error=float((result-ref).abs().max()),
                                 changed=int((result.argmax(-1)!=ref.argmax(-1)).sum()),samples=[])
        names = list(variants)
        for j in range(3+13):
            offset = (seed+j)%len(names)
            for name in names[offset:]+names[:offset]:
                m = variants[name]
                z = data["cpu" if name=="cpu" else "mps"]
                if name!="cpu":
                    torch.mps.synchronize()
                t = perf_counter()
                result = m(z)
                if name!="cpu":
                    torch.mps.synchronize()
                elapsed = (perf_counter()-t)*1000
                if j>=3:
                    details[name]["samples"].append(elapsed)
        for v in details.values():
            v["median"] = median(v["samples"])
        row["runs"][str(count)] = details
        print(family,seed,count,*[round(v["median"],3) for v in details.values()],flush=True)
    return row


def report(families):
    for family in families:
        rows = [json.loads(p.read_text()) for p in sorted((ROOT/"results").glob(f"metal-{family}-*.json"))]
        if not rows:
            raise ValueError(f"missing {family} results")
        print(family,"seeds",[r["seed"] for r in rows])
        for k in ("cpu","mps","metal","prefill"):
            cases = [r["runs"][str(b)][k] for r in rows for b in (1,16,64)]
            print(k,"bytes",median(r["sizes"][k] for r in rows),"ms",
                  *[round(median(r["runs"][str(b)][k]["median"] for r in rows),3) for b in (1,16,64)],
                  "max err",max(v["error"] for v in cases),"differences",sum(v["changed"] for v in cases))


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--families",nargs="+",choices=FAMILIES,default=FAMILIES)
    cli.add_argument("--seeds",nargs="+",type=int,default=[35,58,81])
    cli.add_argument("--report",action="store_true")
    args = cli.parse_args()
    if not args.report:
        if not metal_available():
            cli.error("requires MPS and torch.mps.compile_shader")
        torch.set_num_threads(1)
        for seed in args.seeds:
            for name in args.families:
                if name=="nano" and seed!=35:
                    continue
                result = run(name,seed)
                (ROOT/f"results/metal-{name}-{seed}.json").write_text(json.dumps(result,indent=2)+"\n")
    report(args.families)
