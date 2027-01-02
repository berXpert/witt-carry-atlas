"""Restore the six exact starts and archive previous paired measurements."""
import argparse
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import torch
from wittalgebra.observe import capture_io,project_layers
from wittlearn import discover_coordinates

from examples import large as lm
from examples.model import reload_model,save_model


SEEDS = (35,58,81,104,127,150)
OLD = "aa396c731b9ae3a7704b0b1c98fc0150144cd70d"


def digest(m):
    h = sha256()
    for k,p in m.named_parameters():
        h.update(k.encode())
        h.update(p.detach().numpy().tobytes())
    return h.hexdigest()


def archive(prev):
    base = json.loads((prev/"results/budget-controls.json").read_text())
    rows = base["rows"]
    for s in SEEDS:
        old = json.loads((prev/f"results/budget-50-{s}.json").read_text())
        row = rows[str(s)]
        assert row["windows"]==old["train"]["windows"]
        name = prev/f"dist/budget-50-{s}.pt"
        row.update(block=old["final"],ranks=old["plan"]["ranks"],start=old["initial"],
                   block_digest=digest(reload_model(name)[0]),trace=old["train"]["trace"])
    lm.write(dict(commit=OLD,earlier=base["commit"],rows=rows),"results/previous.json")


def prepare(s,c):
    meta = json.loads(Path("results/previous.json").read_text())["rows"][str(s)]
    source = Path(f"dist/large-prefix-{s}.pt")
    assert sha256(source.read_bytes()).hexdigest()==meta["initial_sha256"]
    m,tok = reload_model(source)
    assert tok==meta["tokenizer"]==c.metadata["tokenizer"]
    layers = {k:m.get_submodule(k) for k in meta["ranks"]}
    gen = torch.Generator().manual_seed(s+4000)
    with torch.no_grad(),capture_io(layers) as moments:
        for _ in range(16):
            m(c.batch(4,gen)[0])
    paths = {key:r.fit() for key,r in moments.items()}
    fitted = project_layers(paths,{k:meta["ranks"][k[0]] for k in paths})
    compact = deepcopy(m,{id(layers[k]):v for k,v in fitted.items()})
    gen = torch.Generator().manual_seed(s+12000)
    batches = [c.batch(4,gen) for _ in range(12)]
    compact,_ = discover_coordinates(compact.eval(),lm.loss,batches,methods=("axes",))
    assert lm.evaluate(compact,c)==meta["start"]
    save_model(compact,tok,f"dist/start-{s}.pt",meta["ranks"])
    print(s,digest(compact),flush=True)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--archive",type=Path)
    cli.add_argument("--seeds",type=int,nargs="+",default=SEEDS)
    args = cli.parse_args()
    torch.set_num_threads(1)
    if args.archive:
        archive(args.archive)
    else:
        c = lm.corpus()
        for s in args.seeds:
            prepare(s,c)
