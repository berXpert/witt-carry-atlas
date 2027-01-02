"""Does the execution basis preserve the optimizer's future? Matched nanochat runs."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
from time import perf_counter

import torch
from examples import large as lm
from examples.model import reload_model,save_model,REVISION
from wittpath.frames import discover,frame_model,scales,install_,simulate,materialize


def digest(m):
    h = sha256()
    for k,p in m.named_parameters():
        h.update(k.encode())
        h.update(p.detach().numpy().tobytes())
    return h.hexdigest()


def step(m,opt,b,j):
    return lm.update(m,opt,b,j,None)[0].detach().item()


def compare(m,opt,ref,other):
    def diff(t,u):
        return float((t.detach()-u.detach()).abs().max())
    worst = Counter()
    for (name,p),(key,r) in zip(m.named_parameters(),ref.named_parameters(),strict=True):
        assert name==key
        worst["weight"] = max(worst["weight"],diff(p,r))
        for k in ("exp_avg","exp_avg_sq","step"):
            worst[k] = max(worst[k],diff(opt.state[p][k],other.state[r][k]))
    return dict(worst)


def search(m,opt,cal,j,dyadic):
    probe = lambda t:t(cal[0][0])
    advance = lambda t,o,n:step(t,o,cal[n],j+n-1)
    start = perf_counter()
    path = discover(m,probe,optimizer=opt,advance=advance,horizons=(0,1,3),dyadic=dyadic)
    path_s = perf_counter()-start
    local = discover(m,probe,dyadic=dyadic)
    old = scales(m)
    info = dict(boundary=j,methods=dict(Counter(path.methods.values())),
                switches=sum(int((old[k]!=s).sum()) for k,s in path.values.items()),
                active=sum(int((s!=1).sum()) for s in path.values.values()),
                coordinates=sum(s.numel() for s in path.values.values()),time_s=path_s,
                current_disagrees=sum(not torch.equal(s,local.values[k]) for k,s in path.values.items()),
                relative_cost=sum(e[path.methods[k]] for k,e in path.errors.items())/
                              sum(e["identity"] for e in path.errors.values()))
    return path.values,local.values,info


@torch.no_grad()
def probe_errors(m,b,policies):
    ref = m(b[0])[:,-lm.SPAN:]
    out = {}
    for key,s in policies.items():
        with simulate(m,values=s):
            q = m(b[0])[:,-lm.SPAN:]
            out[key] = float((q-ref).norm()/ref.norm())
    return out


def run(c,seed,variant,lockstep,previous):
    src = Path(f"dist/large-student-{seed}.pt")
    base,ident = reload_model(src)
    assert ident==c.metadata["tokenizer"]
    ranks = torch.load(src,weights_only=True)["ranks"]
    m = frame_model(base).train()
    opt = torch.optim.AdamW(m.parameters(),lr=lm.LR,weight_decay=.01)
    if lockstep:
        base.train()
        other = torch.optim.AdamW(base.parameters(),lr=lm.LR,weight_decay=.01)
    gen = torch.Generator().manual_seed(seed+1000)
    aux = torch.Generator().manual_seed(seed+30000)
    audit = torch.Generator().manual_seed(seed+33000)
    events,checks,losses,times = [],[],[],[]
    windows = sha256()
    identity = scales(m)
    policies = dict(identity=identity)
    interval = 60
    for j in range(lm.TOTAL):
        b = c.batch(lm.BATCH,gen)
        if j<lm.CUT:
            continue
        for x in b:
            windows.update(x.numpy().tobytes())
        if (j-lm.CUT)%interval==0:
            cal = [c.batch(lm.BATCH,aux) for _ in range(4)]
            values,local,info = search(m,opt,cal,j,variant=="power")
            install_(m,values)
            policies.setdefault("initial",values)
            policies.update(current=local,path=values)
            events.append(info)
            print(seed,variant,info,flush=True)
            probe = c.batch(lm.BATCH,audit)
        start = perf_counter()
        val = step(m,opt,b,j)
        times.append(perf_counter()-start)
        losses.append(val)
        if lockstep:
            other_loss = step(base,other,b,j)
            if variant=="power" and val!=other_loss:
                raise AssertionError((j,val,other_loss))
        if (j-lm.CUT)%interval in (0,7,23,59):
            record = dict(step=j+1,logits=probe_errors(m,probe,policies))
            if lockstep:
                with torch.no_grad():
                    z = base(probe[0])
                    record.update(state=compare(m,opt,base,other),
                                  relative=float((m(probe[0])-z).norm()/z.norm()),
                                  loss_difference=abs(val-other_loss))
            checks.append(record)
    m.eval()
    final = lm.evaluate(m,c)
    deployed = {}
    for k,v in policies.items():
        with simulate(m,values=v):
            deployed[k] = lm.evaluate(m,c)
    # End-of-training calibration is allowed the same first batch from a new draw.
    last = c.batch(lm.BATCH,aux)[0]
    final_local = discover(m,lambda t:t(last),dyadic=variant=="power")
    with simulate(m,values=final_local.values):
        deployed["post"] = lm.evaluate(m,c)
    with simulate(m,bits=8,values=identity):
        deployed["identity8"] = lm.evaluate(m,c)
    with simulate(m,bits=8):
        deployed["path8"] = lm.evaluate(m,c)
    name = f"trajectory-{variant}-{seed}"
    record = dict(seed=seed,mode=variant,revision=REVISION,initial=sha256(src.read_bytes()).hexdigest(),
                  windows=windows.hexdigest(),tokenizer=ident,events=events,steps=checks,
                  losses=losses,final=final,quantized=deployed,digest=digest(m),train_s=sum(times))
    if previous:
        ref = reload_model(previous/"dist"/f"large-fixed-{seed}.pt")[0]
        record["reference"] = digest(ref)
        prior = json.loads((previous/"results"/f"large-fixed-{seed}.json").read_text())
        assert windows.hexdigest()==prior["train"]["windows"] and record["initial"]==prior["initial_sha256"]
        if variant=="power":
            assert record["reference"]==record["digest"] and prior["final"]==final
    elif variant=="power":
        record["reference"] = json.loads(Path("results/references.json").read_text())["runs"][str(seed)]["digest"]
    if variant=="power":
        export = materialize(m)
        with torch.no_grad():
            assert torch.equal(m(last),export(last))
        save_model(export,ident,f"dist/{name}.pt",ranks)
        torch.save(scales(m),f"dist/{name}-scales.pt")
    lm.write(record,f"results/{name}.json")
    print(name,final["test"]["ppl"],{k:v["test"]["ppl"] for k,v in deployed.items()},flush=True)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",nargs="+",type=int,default=[35,58,81,104,127,150])
    cli.add_argument("--variant",choices=["power","real"],default="power")
    cli.add_argument("--previous",type=Path,help="path to prior moving-basis package")
    cli.add_argument("--lockstep",action="store_true",help="retrain reference for every seed")
    args = cli.parse_args()
    torch.set_num_threads(1)
    c = lm.corpus()
    for seed in args.seeds:
        run(c,seed,args.variant,args.lockstep or seed==35,args.previous)
