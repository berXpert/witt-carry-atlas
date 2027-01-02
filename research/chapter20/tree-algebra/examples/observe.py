"""Language-model projection replacement using measured responses only."""
import argparse
import copy
from hashlib import sha256
import json
import math
from pathlib import Path
from statistics import median
from time import perf_counter

import torch
from torch.nn import functional as F

from wittrank import Corpus, LanguageModel
from witthier.model import HierarchyLM
from wittalgebra.observe import capture_io, allocate_ranks, project_layers, sensitivity_costs


ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT.parents[3]
OLD = ROOT.parent/"rank-lm"
if not OLD.is_dir():
    OLD = BASE/"witt-vela-rank-lm/research/chapter20/rank-lm"
PREV = ROOT.parent/"learn-tree"
if not PREV.is_dir():
    PREV = BASE/"witt-vela-learn-tree/research/chapter20/learn-tree"
DIRECT = ROOT.parent/"probe-tree"
if not DIRECT.is_dir():
    DIRECT = BASE/"witt-vela-probe-tree/research/chapter20/probe-tree"
LAYERS = [f"layers.{i}.{name}" for i in range(5)
          for name in (("expand","reduce") if i in (1,4) else ("qkv","out"))]
PARTS = {name:3 for name in LAYERS if name.endswith("qkv")}
LIMIT = 358916


def set_layer(m,name,layer):
    prefix,key = name.rsplit(".",1)
    setattr(m.get_submodule(prefix),key,layer)


def shell(teacher):
    # Never copy a teacher projection. Read only the untouched components.
    with torch.random.fork_rng(devices=[]):
        out = LanguageModel(teacher.config)
    for name in ("source_pos","target_pos","tokens","readout","norms"):
        setattr(out,name,copy.deepcopy(getattr(teacher,name)))
    return out.prepare()


def build(teacher,paths,ranks,dense=False):
    out = shell(teacher)
    for name,p in project_layers(paths,ranks,parts=PARTS,dense=dense).items():
        set_layer(out,name,p)
    return out.prepare()


def nbytes(m):
    return sum(t.numel()*t.element_size() for t in m.state_dict().values())


@torch.no_grad()
def measure(m,c):
    m.prepare()
    data = {}
    for split in ("valid","test"):
        total = n = correct = 0
        for x,y,t in c.batches(split):
            out = m(x,y)
            total += F.cross_entropy(out.flatten(0,1),t.flatten(),reduction="sum").item()
            n += t.numel()
            correct += (out.argmax(-1)==t).sum().item()
        assert n==55712
        data[split] = dict(n=n,ppl=math.exp(total/n),acc=correct/n)
    return dict(bytes=nbytes(m),**data)


def kl(logits,target_logp):
    return F.kl_div(logits.log_softmax(-1),target_logp,log_target=True,
                    reduction="sum")/(logits.numel()//logits.shape[-1])


@torch.no_grad()
def inspect(teacher,c,seed):
    rng = torch.Generator().manual_seed(9000+seed)
    modules = {name:teacher.get_submodule(name) for name in LAYERS}
    start = perf_counter()
    with capture_io(modules) as data:
        for _ in range(8):
            teacher(*c.batch(32,rng)[:2])
    paths = {k:m.fit() for k,m in data.items()}
    assert len(paths)==11 and all(m.count==8192 for m in data.values())
    statistics = sum(v.numel()*v.element_size() for m in data.values()
                     for v in vars(m).values() if torch.is_tensor(v))
    elapsed = perf_counter()-start
    first = {k:1 for k in paths}
    budget = (LIMIT-nbytes(build(teacher,paths,first)))//4+sum(p.cost+len(p.my) for p in paths.values())
    relative = {k:dict(enumerate((1-p.gains.cumsum(0)/p.energy).tolist(),1))
                for k,p in paths.items()}
    assignments = dict(full={k:len(p.gains) for k,p in paths.items()},
                       energy=allocate_ranks(paths,budget),
                       relative=allocate_ranks(paths,budget,losses=relative))
    x,y,_ = c.batch(32,rng)
    target = teacher(x,y).log_softmax(-1)
    start = perf_counter()
    raw = sensitivity_costs(modules,paths,lambda:kl(teacher(x,y),target),
                            parts=PARTS,ranks={k:range(2,len(p.gains)//2+1,2)
                                               for k,p in paths.items()})
    assignments["sensitive"] = allocate_ranks(paths,budget,losses=raw)
    search = perf_counter()-start
    assert (teacher(x,y).log_softmax(-1)==target).all()
    fitted = {name:build(teacher,paths,ranks,dense=name=="full")
              for name,ranks in assignments.items()}
    # Fresh training windows used only for diagnostic mismatch, no selection.
    u,v,_ = c.batch(32,rng)
    logits = teacher(u,v)
    diagnostics = {}
    for name,m in fitted.items():
        result = m(u,v)
        diagnostics[name] = dict(ranks=[assignments[name][k] for k in paths],
                                 logits_relative=float((result-logits).norm()/logits.norm()),
                                 kl=float(kl(result,logits.log_softmax(-1))))
        if name!="full":
            assert nbytes(m)<=LIMIT
    meta = dict(fit_seconds=elapsed,search_seconds=search,statistics_bytes=statistics,
                keys=[list(k) for k in paths],budget=budget,diagnostics=diagnostics,
                trial_costs=[v for v in raw.values()])
    return fitted,meta


def tune(m,teacher,c,seed,mode):
    opt = torch.optim.AdamW(m.parameters(),lr=.001,weight_decay=.01)
    rng = torch.Generator().manual_seed(8000+seed)
    digest = sha256()
    m.train()
    start = perf_counter()
    for j in range(1,301):
        x,y,t = c.batch(16,rng)
        digest.update(torch.cat((x,y),dim=1).byte().numpy().tobytes())
        scale = j/50 if j<=50 else .55+.45*math.cos(math.pi*(j-50)/250)
        opt.param_groups[0]["lr"] = .001*scale
        opt.zero_grad(set_to_none=True)
        out = m(x,y)
        if mode=="labels":
            loss = F.cross_entropy(out.flatten(0,1),t.flatten())
        else:
            with torch.no_grad():
                ref = teacher(x,y).log_softmax(-1)
            loss = kl(out,ref)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(m.parameters(),1.,error_if_nonfinite=True)
        opt.step()
    return dict(seconds=perf_counter()-start,windows=digest.hexdigest())


@torch.no_grad()
def time_models(models,c):
    x,y,_ = c.batch(16,torch.Generator().manual_seed(42))
    samples = {k:dict(batch1=[],batch16=[],generate32=[]) for k in models}
    names = list(models)
    for r in range(-2,9):
        i = r%len(names)
        for name in names[i:]+names[:i]:
            m = models[name]
            for task,f in [("batch1",lambda:m(x[:1],y[:1])),
                           ("batch16",lambda:m(x,y)),
                           ("generate32",lambda:m.generate(x[:1]))]:
                start = perf_counter()
                f()
                if r>=0:
                    samples[name][task].append(1e3*(perf_counter()-start))
    return samples


def trial(c,seed,recover=True):
    teacher,abc = LanguageModel.load(OLD/"dist"/f"dense-{seed}.pt")
    assert abc==c.alphabet
    models,meta = inspect(teacher,c,seed)
    models["teacher"] = teacher
    recovery = {}
    if recover:
        for mode in ("distill","labels"):
            m = copy.deepcopy(models["sensitive"])
            recovery[mode] = tune(m,teacher,c,seed,mode)
            models[mode] = m.prepare()
        assert recovery["distill"]["windows"]==recovery["labels"]["windows"]
    for name,folder,tag in [("interleaved",DIRECT,"rewire-tree-interleave"),
                             ("prior_tree",PREV,"select_bytes_active")]:
        old,alphabet = HierarchyLM.load(folder/"dist"/f"{tag}-{seed}.pt")
        assert alphabet==abc
        models[name] = old
    dense,abc = LanguageModel.load(PREV/"dist"/f"equal-dense1500-{seed}.pt")
    assert abc==c.alphabet
    models["dense1500"] = dense
    scores = {k:measure(m,c) for k,m in models.items()}
    prior = json.loads((PREV/"results"/f"select_bytes_active-{seed}.json").read_text())
    assert abs(prior["test"]["ppl"]-scores["prior_tree"]["test"]["ppl"])<1e-5
    scores["prior_tree"]["before"] = prior["before"]["ppl"]
    times = time_models(models,c)
    for name,s in scores.items():
        print(seed,name,s["bytes"],round(s["valid"]["ppl"],5),round(s["test"]["ppl"],5),
              round(median(times[name]["batch16"]),4),flush=True)
    return dict(seed=seed,sha256=c.sha256,torch=str(torch.__version__),meta=meta,
                scores=scores,timing_ms=times,recovery=recovery)


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",nargs="+",type=int,default=[35,58,81])
    cli.add_argument("--preview",action="store_true",help="skip updates and disk output")
    args = cli.parse_args()
    torch.set_num_threads(1)
    c = Corpus(OLD/"dist/shakespeare.txt")
    for seed in args.seeds:
        row = trial(c,seed,not args.preview)
        if not args.preview:
            (ROOT/f"results/observe-{seed}.json").write_text(json.dumps(row,indent=2)+"\n")
