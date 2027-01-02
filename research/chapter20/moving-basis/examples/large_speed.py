"""Retiming, including a full matched controller interval, with rotated order."""
import argparse
from statistics import mean,median
from time import perf_counter

import torch
import torch.nn.functional as F

from examples.large import BATCH,CUT,LR,SPAN,corpus,update,write
from examples.large_report import read
from examples.model import reload_model
from wittmove.pairs import PairwiseBasis
from wittmove.transport import EvolvingBasis


def divergence(c,g,models,opts,controllers,seed):
    # The copies agree before step 170's basis move. Probe the effect of
    # installing it, and of subsequent matched updates, on *training* windows.
    x,_ = c.batch(2*BATCH,torch.Generator().manual_seed(seed+18000))
    keys = ("fixed","evolving")
    results = []
    for count in range(9):
        if count:
            batch = c.batch(BATCH,g)
            for key in keys:
                update(models[key],opts[key],batch,CUT+49+count,controllers[key])
        if count not in (0,1,8):
            continue
        with torch.no_grad():
            z,u = (models[key](x)[:,-SPAN:] for key in keys)
            row = dict(updates=count,relative=float((u-z).norm()/z.norm()))
            if count==0:
                assert row["relative"]<1e-5
                baseline = z,u
            else:
                a,b = (z-baseline[0]).flatten(),(u-baseline[1]).flatten()
                row.update(cosine=float(F.cosine_similarity(a.double(),b.double(),dim=0)),
                           ratio=float(b.norm()/a.norm()))
            results.append(row)
    return results


def time_trial(seed,c,offset):
    # Replay the first fifty continuation steps. No changes to checkpoints.
    models,opts,controllers,measurements = {},{},{},{}
    modes = ("dense","fixed","evolving","pairs")
    for key in modes:
        source = "prefix" if key=="dense" else "student"
        model,identifier = reload_model(f"dist/large-{source}-{seed}.pt")
        assert identifier==c.metadata["tokenizer"]
        models[key] = model
        opts[key] = torch.optim.AdamW(model.parameters(),lr=LR,weight_decay=.01)
        controllers[key] = (EvolvingBasis(model,opts[key],interval=50,window=8,policy="drift")
                            if key=="evolving" else None)
        if key=="pairs":
            controllers[key] = PairwiseBasis(model,opts[key],interval=25)
        measurements[key] = dict(forward_ms=[],update_ms=[],controller_ms=0.)

    def order(j):
        start = (offset+j)%len(modes)
        return modes[start:]+modes[:start]

    g = torch.Generator().manual_seed(seed+1000)
    for _ in range(CUT):
        c.batch(BATCH,g)
    batches = [c.batch(BATCH,g) for _ in range(50)]
    with torch.no_grad():
        for j,(x,_) in enumerate(batches[:14]):
            for key in order(j):
                begin = perf_counter()
                models[key](x)
                elapsed = 1000*(perf_counter()-begin)
                if j>=2:
                    measurements[key]["forward_ms"].append(elapsed)
    for model in models.values():
        model.train()
    probe,_ = c.batch(2*BATCH,torch.Generator().manual_seed(seed+18000))
    paired_response = []
    for j,batch in enumerate(batches):
        for key in order(j):
            begin = perf_counter()
            loss,event,overhead = update(models[key],opts[key],batch,CUT+j,controllers[key])
            measurements[key]["update_ms"].append(1000*(perf_counter()-begin))
            measurements[key]["controller_ms"] += 1000*overhead
            if j==39:
                recorded = read(key,seed)["train"]["trace"][0]
                assert abs(recorded-float(loss.detach()))<1e-5
            if j==49 and key=="evolving":
                assert event["changed"]==read(key,seed)["train"]["events"][0]["event"]["changed"]
        if j in (24,25,32):
            with torch.no_grad():
                z,u = (models[k](probe)[:,-SPAN:] for k in ("fixed","pairs"))
                row = dict(updates=j-24,relative=float((u-z).norm()/z.norm()))
                if j==24:
                    assert row["relative"]<1e-5
                    baseline = z,u
                else:
                    a,b = (z-baseline[0]).flatten(),(u-baseline[1]).flatten()
                    row.update(cosine=float(F.cosine_similarity(a.double(),b.double(),dim=0)),
                               ratio=float(b.norm()/a.norm()))
                paired_response.append(row)
    for key,row in measurements.items():
        print(seed,key,"median forward, median step, mean step, controller ms per step",
              round(median(row["forward_ms"]),2),round(median(row["update_ms"]),2),
              round(mean(row["update_ms"]),2),round(row["controller_ms"]/50,2))
    response = divergence(c,g,models,opts,controllers,seed)
    write(dict(seed=seed,offset=offset,samples=measurements,response=response,paired_response=paired_response),
          f"results/large-timing-{seed}.json")


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",type=int,nargs="+",default=[35,58,81])
    args = cli.parse_args()
    torch.set_num_threads(1)
    windows = corpus()
    for i,s in enumerate(args.seeds):
        time_trial(s,windows,i)
