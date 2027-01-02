"""Teacher-forced Shakespeare from exact previous starts with integer factor pairs."""
import argparse
from contextlib import nullcontext
from hashlib import sha256
import json
from pathlib import Path
from time import perf_counter

import torch
from examples import large as lm
from examples.starts import digest,SEEDS
from examples.model import reload_model,save_model
from examples.runs import update
from wittstep.native import backend,native_model
from wittdyn.precision import integer_training


MODES = {"eight":(8,120),"four":(4,120),"late":(4,300),"fp":(8,360)}


def run(seed,c,mode):
    bits,cut = MODES[mode]
    meta = json.loads(Path("results/previous.json").read_text())["rows"][str(seed)]
    m,tok = reload_model(f"dist/start-{seed}.pt")
    assert tok==meta["tokenizer"]==c.metadata["tokenizer"]
    assert c.metadata["sha256"]==meta["corpus"]
    initial = digest(m)
    m.train()
    gen = torch.Generator().manual_seed(seed+1000)
    opt = torch.optim.AdamW(m.parameters(),lr=lm.LR,weight_decay=.01)
    stream = sha256()
    losses,times = [],[]
    start = perf_counter()
    for j in range(lm.TOTAL):
        b = c.batch(lm.BATCH,gen)
        if j<lm.CUT:
            continue
        for x in b:
            stream.update(x.numpy().tobytes())
        t = perf_counter()
        scope = integer_training(m,weight_bits=bits) if j>=cut else nullcontext()
        with scope as names:
            if names is not None:
                assert len(names)==36
            losses.append(update(m,opt,b,j,"plain"))
        times.append(perf_counter()-t)
        if (j+1)%40==0:
            print(seed,mode,j+1,losses[-1],round(perf_counter()-start,2),flush=True)
    elapsed = perf_counter()-start
    assert stream.hexdigest()==meta["windows"]
    states = {str(x.dtype) for state in opt.state.values() for x in state.values()}
    assert states=={"torch.float32"} and all(p.dtype==torch.float32 for p in m.parameters())
    m.eval()
    name = f"precision-{mode}-{seed}"
    save_model(m,tok,f"dist/{name}.pt",meta["ranks"])
    master = lm.evaluate(m,c)
    packed = {}
    for w in ([bits] if mode!="fp" else [8,4]):
        deployed = native_model(m,weight_bits=w)
        packed[w] = lm.evaluate(deployed,c)
        del packed[w]["params"]
    row = dict(seed=seed,mode=mode,windows=stream.hexdigest(),initial=initial,
               backend=backend(),start_integer=cut,weight_bits=bits,hidden_bits=8,
               train_s=elapsed,steps_s=times,losses=losses,master=master,packed=packed,
               digest=digest(m),optimizer_dtypes=sorted(states))
    lm.write(row,f"results/{name}.json")
    print(name,master["test"]["ppl"],packed[bits]["test"]["ppl"],flush=True)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",nargs="+",type=int,default=SEEDS)
    cli.add_argument("--modes",nargs="+",choices=MODES,default=["eight","four","late"])
    args = cli.parse_args()
    torch.set_num_threads(1)
    print(backend())
    c = lm.corpus()
    for s in args.seeds:
        for mode in args.modes:
            run(s,c,mode)
