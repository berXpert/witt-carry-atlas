"""Matched optimizer updates from exact dense and compressed checkpoint starts."""
import argparse
from copy import deepcopy
from hashlib import sha256
from time import perf_counter

import torch
from torch.nn import functional as F

from examples import large as lm
from examples.model import reload_model, REVISION
from examples.starts import digest
from wittstep.suffix import suffix_logits
from wittdyn.depend import RowProgram


CASES = {
    "suffix": (None, tuple(range(63,127))),
    "scattered": (None, (0,18,36,54,72,90,108,126)),
    "early": (None, tuple(range(7,64,8))),
    "narrow": (4, (126,)),
    "islands": (2, (30,78,126)),
}
SEEDS = (35,58,81)
BATCH, LENGTH, STEPS, WARM = 4, 127, 12, 3


def weights(module):
    return sum(p.numel() for p in module.parameters() if p.ndim == 2)


def counts(m):
    blocks = []
    for b in m.transformer.h:
        a = b.attn
        blocks.append(dict(kv=weights(a.c_k)+weights(a.c_v),
                           q=weights(a.c_q),
                           tail=weights(a.c_proj)+weights(b.mlp)))
    return dict(blocks=blocks, head=weights(m.lm_head))


def batches(c, seed):
    g = torch.Generator().manual_seed(seed+31000)
    h = sha256()
    result = []
    for _ in range(STEPS+1):
        x, t = c.batch(BATCH, g)
        y = torch.cat((x[:,1:], t[:,-1:]), 1)
        assert torch.equal(y[:, -64:], t)
        for a in (x,y):
            h.update(a.numpy().tobytes())
        result.append((x,y))
    return result, h.hexdigest()


def logits(method, model, x, program):
    p = program.plan.positions
    if method == "auto":
        return program(x)
    if method == "full":
        return model(x)[:,p]
    if method == "crop":
        x = x[:,:max(p)+1]
    z = suffix_logits(model, x, x.size(1)-min(p), stable=True)
    return z[:,tuple(i-min(p) for i in p)]


@torch.no_grad()
def maximum(a, b):
    return max(float((x-y).abs().max()) for x,y in zip(a,b,strict=True))


def update(method, model, opt, x, y, program):
    start = perf_counter()
    opt.zero_grad(set_to_none=True)
    z = logits(method, model, x, program)
    loss = F.cross_entropy(z.flatten(0,1), y.flatten())
    loss.backward()
    torch.nn.utils.clip_grad_norm_(model.parameters(), 1., error_if_nonfinite=True)
    opt.step()
    seconds = perf_counter()-start
    return dict(seconds=seconds, loss=float(loss.detach())), z.detach()


def trial(base, data, case):
    width, p = CASES[case]
    methods = ["full", "suffix", "auto"]
    if max(p) < LENGTH-1:
        methods.append("crop")
    models = {k:deepcopy(base).train() for k in methods}
    if width is not None:
        for m in models.values():
            m.window_sizes = [(width,0)]*len(m.transformer.h)
    opts = {k:torch.optim.AdamW(m.parameters(), lr=.00015, weight_decay=.01)
            for k,m in models.items()}
    start = perf_counter()
    program = RowProgram(models["auto"], LENGTH, p)
    setup = perf_counter()-start
    rows = []
    for j,(x,t) in enumerate(data[:-1]):
        order = methods[j%len(methods):] + methods[:j%len(methods)]
        y = t[:,p]
        step, pred = {}, {}
        for k in order:
            step[k], pred[k] = update(k, models[k], opts[k], x, y, program)
        for k in methods[1:]:
            step[k]["logits"] = maximum([pred[k]], [pred["full"]])
            if j in (0,STEPS-1):
                def params(key):
                    return list(models[key].parameters())
                def gradients(key):
                    return [a.grad for a in params(key)]
                step[k]["grad"] = maximum(gradients(k),gradients("full"))
                step[k]["parameters"] = maximum(params(k),params("full"))
        rows.append(step)
    x,t = data[-1]
    with torch.no_grad():
        z = {k:m(x)[:,p] for k,m in models.items()}
        loss = {k:float(F.cross_entropy(a.flatten(0,1), t[:,p].flatten())) for k,a in z.items()}
        gap = {k:float((a-z["full"]).norm()/z["full"].norm()) for k,a in z.items()}
    d = program.plan
    return dict(seconds=setup, positions=p, windows=d.windows, layers=d.layers,
                embeddings=d.embeddings, steps=rows, probe_loss=loss, probe_relative=gap)


def run(seed, c):
    data, h = batches(c, seed)
    for kind, name in (("dense","large-prefix"), ("floor","start")):
        model, tokenizer = reload_model(f"dist/{name}-{seed}.pt")
        assert tokenizer == c.metadata["tokenizer"]
        record = dict(revision=REVISION, seed=seed, kind=kind, checkpoint=digest(model),
                      batch=BATCH, length=LENGTH, warm=WARM, steps=STEPS, windows=h,
                      tokenizer=tokenizer, torch=torch.__version__, weights=counts(model), cases={})
        for case in CASES:
            row = trial(model, data, case)
            record["cases"][case] = row
            print(seed, kind, case, round(sum(t["auto"]["seconds"] for t in row["steps"]),3),
                  row["probe_relative"], flush=True)
        lm.write(record, f"results/depend-{kind}-{seed}.json")


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds", nargs="+", type=int, default=SEEDS)
    args = cli.parse_args()
    torch.set_num_threads(1)
    corpus = lm.corpus()
    for seed in args.seeds:
        run(seed, corpus)
