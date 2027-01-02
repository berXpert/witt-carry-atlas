"""Compare function-preserving coordinates with the same remaining training stream."""
import argparse
from dataclasses import asdict
from hashlib import sha256
from pathlib import Path
import json
import torch
from torch.nn import functional as F
from wittrank import Corpus
from wittlearn.coordinates import METHODS,discover_coordinates
from examples.model import inputs, logits, train, evaluate, reload_model, save_model, REVISION


def loss(model,batch):
    x,y,t = batch
    z = logits(model,inputs(x,y))
    return F.cross_entropy(z.flatten(0,1),t.flatten())


def sample(c,seed,size,count):
    gen = torch.Generator().manual_seed(seed)
    batches = [c.batch(size,gen) for _ in range(count)]
    digest = sha256()
    for batch in batches:
        for x in batch:
            digest.update(x.numpy().tobytes())
    return batches,digest.hexdigest()


def run(seed,cut,percent,modes,*,steps=10):
    label = f"{cut}-{percent}-{seed}"
    c = Corpus()
    path = Path(f"dist/initial-{label}.pt")
    model,abc = reload_model(path)
    assert abc==c.alphabet
    ranks = torch.load(path,weights_only=True)["ranks"]
    calibration,ch = sample(c,seed+12000,16,12)
    trial,th = sample(c,seed+13000,8,steps)
    score,sh = sample(c,seed+14000,16,8)
    probe,ph = sample(c,seed+15000,16,1)
    with torch.no_grad():
        reference = model(inputs(*probe[0][:2]))
    runs = {}
    for mode in modes:
        name = f"coords-{mode}-{label}"
        if mode=="auto":
            student,report = discover_coordinates(model,loss,calibration,trial=trial,score=score,methods=METHODS,
                                                  lr=.0005 if cut==900 else .002,seed=seed+16000)
        else:
            student,report = discover_coordinates(model,loss,calibration,methods=(mode,),seed=seed+16000)
        with torch.no_grad():
            error = (student(inputs(*probe[0][:2]))-reference).norm()/reference.norm()
            assert error<1e-5
        row = dict(seed=seed,mode=mode,cut=cut,percent=percent,corpus=c.sha256,revision=REVISION,
                   hashes=[ch,th,sh,ph],report=asdict(report),relative=float(error),
                   rank_map=ranks,initial_sha256=sha256(path.read_bytes()).hexdigest())
        print(name,"chose",report.chosen,"change",float(error),flush=True)
        if report.chosen in runs:
            # Deterministic identical starting tensors. Reuse the same trajectory.
            previous,initial = runs[report.chosen]
            assert all(torch.equal(v,initial[k]) for k,v in student.state_dict().items())
            row.update({k:previous[k] for k in ("train","middle_train","final") if k in previous})
            row["reuse"] = previous["mode"]
        else:
            initial = {k:v.clone() for k,v in student.state_dict().items()}
            if cut<900:
                row["middle_train"] = train(student,c,seed+1000,900,.003,start=cut)
            row["train"] = train(student,c,seed+8000,300,.001)
            row["final"] = evaluate(student,c)
            runs[report.chosen] = row,initial
        Path(f"results/{name}.json").write_text(json.dumps(row,indent=2)+"\n")
        if mode=="auto":
            assert "reuse" not in row
            save_model(student,abc,f"dist/{name}.pt",ranks)
        print(name,row["final"],flush=True)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",type=int,nargs="+",default=[35,58,81,104,127,150])
    cli.add_argument("--cut",type=int,choices=(300,900),default=900)
    cli.add_argument("--percent",type=int,choices=(25,50),default=50)
    cli.add_argument("--modes",nargs="+",choices=("auto",*METHODS),default=["auto","balanced"])
    args = cli.parse_args()
    torch.set_num_threads(1)
    for seed in args.seeds:
        order = sorted(dict.fromkeys(args.modes),key=lambda x:x!="auto")
        run(seed,args.cut,args.percent,order)
