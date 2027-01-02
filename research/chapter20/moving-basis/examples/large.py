"""BPE nanochat enlargement, matched training streams, no pretrained weights."""
import argparse
from dataclasses import asdict
from hashlib import sha256
import json
import math
from pathlib import Path
from statistics import median
from time import perf_counter

import torch
from torch.nn import functional as F
from nanochat.gpt import GPT,GPTConfig
from wittmove.language import LanguageWindows,language_metrics
from examples.model import REVISION,save_model,reload_model
from wittrank.corpus import verify


SPAN = 64
BATCH = 4
CUT = 120
TOTAL = 360
LR = .0015


def corpus():
    import tokenizers
    source = Path("dist/shakespeare.txt").read_bytes()
    check = verify(source)
    c = LanguageWindows(source.decode(),span=SPAN,vocab_size=1024)
    c.metadata.update(sha256=check,version=tokenizers.__version__)
    return c


def loss(m,batch):
    x,t = batch
    z = m(x)[:,-SPAN:]
    return F.cross_entropy(z.flatten(0,1),t.flatten())


def update(m,opt,batch,j,controller):
    event,overhead = None,0.
    opt.param_groups[0]["lr"] = LR*min((j+1)/30,1)*(.55+.45*math.cos(math.pi*j/TOTAL))
    opt.zero_grad(set_to_none=True)
    value = loss(m,batch)
    value.backward()
    torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True)
    if controller:
        t = perf_counter()
        controller.observe()
        overhead += perf_counter()-t
    opt.step()
    if controller:
        t = perf_counter()
        event = controller.update()
        overhead += perf_counter()-t
    return value,event,overhead


def train(m,c,seed,start,stop,policy=None):
    m.train()
    opt = torch.optim.AdamW(m.parameters(),lr=LR,weight_decay=.01)
    controller = None
    if policy=='pairs':
        from wittmove import PairwiseBasis
        controller = PairwiseBasis(m,opt,interval=25)
    elif policy:
        from wittmove.transport import EvolvingBasis
        controller = EvolvingBasis(m,opt,interval=50,window=8,policy=policy)
    gen = torch.Generator().manual_seed(seed+1000)
    digest = sha256()
    trace,events,samples = [],[],[]
    overhead = 0.
    begin = perf_counter()
    for j in range(stop):
        batch = c.batch(BATCH,gen)
        if j<start:
            continue
        digest.update(batch[0].numpy().tobytes())
        digest.update(batch[1].numpy().tobytes())
        t0 = perf_counter()
        value,event,elapsed_controller = update(m,opt,batch,j,controller)
        overhead += elapsed_controller
        if event is not None:
            events.append(dict(step=j+1,event=event))
        samples.append(perf_counter()-t0)
        if (j+1)%40==0:
            assert torch.isfinite(value)
            trace.append(float(value.detach()))
            print(seed,j+1,trace[-1],round(perf_counter()-begin,3),len(events),flush=True)
    elapsed = perf_counter()-begin
    m.eval()
    m.zero_grad(set_to_none=True)
    return dict(seconds=elapsed,median_ms=1000*median(samples),mean_ms=1000*elapsed/(stop-start),
                controller_seconds=overhead,trace=trace,events=events,windows=digest.hexdigest(),
                start=start,stop=stop)


@torch.no_grad()
def evaluate(m,c):
    results = dict(params=sum(p.numel() for p in m.parameters()))
    for split in ("valid","test"):
        nats = 0.
        count = nbytes = 0
        for x,t in c.batches(split):
            z = m(x)[:,-SPAN:]
            nats += float(F.cross_entropy(z.flatten(0,1),t.flatten(),reduction="sum"))
            count += t.numel()
            nbytes += int(c.byte_lengths[t].sum())
        results[split] = language_metrics(nats,count,nbytes)
    return results


def write(out,path):
    Path(path).write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")


def build(seed,c):
    torch.manual_seed(seed)
    cfg = GPTConfig(sequence_len=128,vocab_size=c.vocab,n_layer=6,n_head=6,
                    n_kv_head=6,n_embd=384,window_pattern="L")
    m = GPT(cfg,pad_vocab_size_to=1)
    m.init_weights()
    before = train(m,c,seed,0,CUT)
    save_model(m,c.metadata["tokenizer"],f"dist/large-prefix-{seed}.pt")
    out = dict(seed=seed,revision=REVISION,config=vars(cfg),corpus=c.metadata,
               batch=BATCH,cut=CUT,total=TOTAL,lr=LR,prefix=before,initial=evaluate(m,c))
    write(out,f"results/large-prefix-{seed}.json")
    print(seed,"prefix",out["initial"],flush=True)
    continuation(seed,c,"dense")


def continuation(seed,c,mode):
    path = "prefix" if mode=="dense" else "student"
    src = Path(f"dist/large-{path}-{seed}.pt")
    digest = sha256(src.read_bytes()).hexdigest()
    m,identifier = reload_model(src)
    assert c.metadata["tokenizer"]==identifier
    meta = json.loads(Path(f"results/large-{path}-{seed}.json").read_text())
    training = train(m,c,seed,CUT,TOTAL,{"evolving":"drift","pairs":"pairs"}.get(mode))
    final = evaluate(m,c)
    dest = f"dist/large-{mode}-{seed}.pt"
    save_model(m,identifier,dest,meta.get("ranks"))
    again,check = reload_model(dest)
    assert check==identifier
    probe = c.batch(2,torch.Generator().manual_seed(seed+7200))[0]
    with torch.no_grad():
        torch.testing.assert_close(m(probe),again(probe),rtol=0,atol=0)
    row = dict(mode=mode,seed=seed,initial_sha256=digest,train=training,final=final,
               corpus=c.metadata["sha256"],revision=REVISION,tokenizer=identifier)
    write(row,f"results/large-{mode}-{seed}.json")
    print(seed,mode,final,flush=True)


def fit(seed,c):
    from wittplan import fit_projections
    from wittlearn import discover_coordinates
    teacher,identifier = reload_model(f"dist/large-prefix-{seed}.pt")
    assert identifier==c.metadata["tokenizer"]
    modules = {name:m for name,m in teacher.named_modules() if
               name.startswith("transformer.h.") and name.endswith((".c_q",".c_k",".c_v",".c_fc",".c_proj"))}
    assert len(modules)==36
    gen = torch.Generator().manual_seed(seed+4000)
    data = [c.batch(BATCH,gen)[0] for _ in range(16)]
    probe = c.batch(2*BATCH,gen)[0]
    budget = sum(m.weight.numel() for m in modules.values())//2
    initial,details = fit_projections(teacher,modules,data,probe,budget,method="fisher",seed=seed+5000,
                                      rank_step=16,select=lambda y:y[:,-SPAN:])
    print(seed,"fit",details.selected_parameters,flush=True)
    gen = torch.Generator().manual_seed(seed+12000)
    gradients = [c.batch(BATCH,gen) for _ in range(12)]
    student,report = discover_coordinates(initial,loss,gradients,methods=("axes",))
    sample = c.batch(BATCH,torch.Generator().manual_seed(seed+15000))[0]
    with torch.no_grad():
        base = initial(sample)
        rel = float((student(sample)-base).norm()/base.norm())
        assert rel<1e-5
    scores = evaluate(student,c)
    save_model(student,identifier,f"dist/large-student-{seed}.pt",details.ranks)
    row = dict(seed=seed,revision=REVISION,fit=asdict(details),ranks=details.ranks,
               coordinate=asdict(report),relative=rel,initial=scores,budget=budget)
    write(row,f"results/large-student-{seed}.json")
    print(seed,"student",scores,flush=True)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",type=int,nargs="+",default=[35,58,81,104,127,150])
    cli.add_argument("--modes",nargs="+",choices=("build","fit","fixed","evolving","pairs"),
                     default=["build","fit","fixed","evolving","pairs"])
    args = cli.parse_args()
    torch.set_num_threads(1)
    windows = corpus()
    for s in args.seeds:
        for operation in args.modes:
            if operation=="build":
                build(s,windows)
            elif operation=="fit":
                fit(s,windows)
            else:
                continuation(s,windows,operation)
