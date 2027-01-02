"""Train, export, recover and score actual encoder-decoder weights on held-out inputs."""
import argparse
import platform
import time
from pathlib import Path

import numpy as np
import torch
from torch.nn import functional as F

from wittcommon import local, orthogonal
from wittcommon.transformer import Transformer


def translate(source):
    """Reverse a string, then cycle its 16 symbols by five places. 0 is BOS."""
    return (source.flip(1) + 4) % 16 + 1


def prefix(target):
    return F.pad(target[:,:-1], (1,0), value=0)


def data(seed, steps, batch=32, length=8):
    if steps < 1 or batch < 1 or not 1 <= length <= 8 or steps*batch+512 > 16**length:
        raise ValueError("require positive batches and room for 512 held-out strings")
    g = torch.Generator().manual_seed(1000+seed)
    train = torch.randint(1,17,(steps*batch,length),generator=g)
    seen = {tuple(x) for x in train.tolist()}
    test = []
    while len(test) < 512:
        for row in torch.randint(1,17,(512,length),generator=g).tolist():
            if tuple(row) not in seen:
                seen.add(tuple(row))
                test.append(row)
    return train.view(steps,batch,length),torch.tensor(test[:512])


@torch.no_grad()
def assess(model,x):
    target = translate(x)
    logits = model(x,prefix(target))
    loss = F.cross_entropy(logits.flatten(0,1),target.flatten())
    preds = model.generate(x)
    eq = preds == target
    print(f"CE {loss.item():.5f} greedy token {eq.sum().item()}/{eq.numel()} "
          f"complete {eq.all(1).sum().item()}/{len(x)}")
    return logits,preds


def train(train_x,test,seed,groups,width=64,*,basis="learned"):
    torch.manual_seed(seed)
    model = Transformer(width=width,groups=groups)
    if basis != "learned":
        if groups == 1 or basis not in ("identity","frozen"):
            raise ValueError("basis ablation needs a grouped model and a known mode")
        model.fixed = torch.eye(groups) if basis == "identity" else model.rotation().detach()
        model.raw = None
    opt = torch.optim.AdamW(model.parameters(), lr=.003*(64/width)**0.5, weight_decay=.01)
    print(f"groups {groups} parameters {sum(p.numel() for p in model.parameters())}")
    elapsed = 0.
    for i,src in enumerate(train_x,1):
        start = time.perf_counter()
        opt.zero_grad(set_to_none=True)
        target = translate(src)
        y = model(src,prefix(target))
        loss = F.cross_entropy(y.flatten(0,1),target.flatten())
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(),1.)
        opt.step()
        elapsed += time.perf_counter()-start
        if i in (50,100,200,len(train_x)):
            print(f" step {i} train seconds {elapsed:.3f}",end=" ")
            assess(model.eval(),test)
            model.train()
    return model.eval()


def run(seed,steps,save,wide=False):
    width = 1024 if wide else 64
    train_x,x = data(seed,steps,batch=16 if wide else 32)
    print("width",width)
    print(f"\nseed {seed}, {len(train_x)*len(train_x[0])} train examples, 512 distinct held-out")
    for groups in ((16,) if wide else (1,4)):
        trained = train(train_x,x,seed,groups,width)
        dense = trained if groups == 1 else trained.dense()
        # Only the exported matrices enter discovery. No latent Q or group count.
        arrays = [w.numpy() for w in dense.weights()]
        fitted = dense.compress()
        if groups == 1:
            bounds = local.lower_bounds(arrays)
            print("  unrestricted fit", fitted is not None,
                  "general split",orthogonal.discover(arrays,tol=1e-5) is not None)
            print("  lower bound per g (max over members)",
                  {g:round(max(v),5) for g,v in bounds.items()})
            print("  minimum over all tested g and members",round(min(map(min,bounds.values())),5))
            matches = (dense.generate(x.roll(1,0)) == translate(x)).all(1).sum()
            print(f"  permuted source complete {matches.item()}/512")
            continue
        assert fitted is not None and fitted.g == groups
        print("  exported weights", len(arrays), "recovered g",fitted.g,
              "worst relative residual",f"{max(fitted.residuals):.3g}")
        print("  dense export",end=" ")
        ref,pred = assess(dense,x)
        print("  recovered",end=" ")
        out,got = assess(fitted,x)
        with torch.no_grad():
            raw = trained(x,prefix(translate(x)))
        print(f"  max logit errors trained/export {(ref-raw).abs().max().item():.3g} "
              f"recovered/export {(out-ref).abs().max().item():.3g} "
              f"greedy token mismatches {(got!=pred).sum().item()}")
        torch.testing.assert_close(out,ref,rtol=1e-4,atol=1e-4)
        torch.testing.assert_close(raw,ref,rtol=1e-4,atol=1e-4)
        assert torch.equal(pred,got)
        matches = (fitted.generate(x.roll(1,0)) == translate(x)).all(1).sum()
        print(f"  permuted source complete {matches.item()}/512")
        print("  example",x[0].tolist(),"->",got[0].tolist(),"target",translate(x)[0].tolist())
        if save:
            torch.save(dense.state_dict(), Path(save)/f"reverse-{width}-{seed}.pt")


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--seeds",nargs="+",type=int,default=[35,58,81])
    cli.add_argument("--steps",type=int,default=300)
    cli.add_argument("--wide",action="store_true",help="train only the width-1024 structured model")
    cli.add_argument("--save", help="existing directory for dense exports")
    args = cli.parse_args()
    torch.set_num_threads(1)
    print(platform.machine(),platform.python_version(),torch.__version__,np.__version__,
          "float32 CPU, threads",torch.get_num_threads())
    for s in args.seeds:
        run(s,args.steps,args.save,args.wide)
