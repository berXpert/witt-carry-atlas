"""Offline block-plus-rank and pure SVD controls. Run python -m examples.fit."""
from argparse import ArgumentParser
from pathlib import Path

import numpy as np

from wittrank.fit import fit, fit_model, error_floor


def synthetic():
    rng = np.random.default_rng(35)
    g,r = 4,8
    q = np.linalg.qr(rng.normal(size=(g,g)))[0]
    print("Control: case m n r slots block one_sweep fit lower_bound svd_rank svd_error")
    for m,n in [(96,96),(192,96),(96,192)]:
        mask = np.arange(m)[:,None]//(m//g)==np.arange(n)//(n//g)
        base = mask * rng.normal(size=(m,n))
        signal = base + .2*rng.normal(size=(m,r)) @ rng.normal(size=(r,n))/np.sqrt(r)
        out = np.kron(q,np.eye(m//g))
        inp = np.kron(q,np.eye(n//g))
        for label,a in [("exact",signal),("noisy",signal+.01*rng.normal(size=(m,n))),
                        ("iid",rng.normal(size=(m,n)))]:
            x = out @ a @ inp.T
            p = fit(x,g,r,q_in=q,q_out=q)
            first = fit(x,g,r,q_in=q,q_out=q,max_iter=1,complete=False)
            low = error_floor(x,g,r,q_in=q,q_out=q)
            # Include the fixed Q in the control's storage budget.
            k = p.slots//(m+n)
            sv = np.linalg.svd(x,compute_uv=False)
            err = np.linalg.norm(sv[k:])/np.linalg.norm(sv)
            print(label,m,n,r,p.slots,*(f"{z:.6g}" for z in
                  (p.history[0],first.relative_error,p.relative_error,low)),k,f"{err:.6g}")
            assert p.relative_error+1e-10 >= low
            if label=="exact":
                assert p.relative_error < 1e-10


def matrices(model):
    from wittrank import Projection
    for module in model.modules():
        if isinstance(module, Projection):
            yield module


def control(dense,groups,rank):
    """Return dense products of truncated factors, plus charged factor budget."""
    import torch
    # Both control and approximation preserve embedding, bias, norm and
    # position values. Allocate each matrix the same or fewer weight scalars.
    result = dense.dense()
    total = sum(p.numel() for p in dense.parameters())
    with torch.no_grad():
        for layer in matrices(result):
            a = layer.matrix().cpu().double().numpy()
            cost = a.size//groups+sum(a.shape)*rank
            k = min(cost//sum(a.shape),min(a.shape))
            u,s,v = np.linalg.svd(a,full_matrices=False)
            total += k*sum(a.shape)-a.size
            layer.blocks.copy_(torch.tensor((u[:,:k]*s[:k]) @ v[:k,:]).reshape_as(layer.blocks))
    return result,total


def stats(dense,approx,groups,rank):
    """Relative error and floor over the ten maps."""
    orig = list(matrices(dense))
    fitted = list(matrices(approx))
    total = lo = err = 0.
    for a,b in zip(orig,fitted):
        w = a.matrix().detach().cpu().double().numpy()
        x = b.matrix().detach().cpu().double().numpy()
        norm2 = np.square(w).sum()
        total += norm2
        err += np.square(w-x).sum()
        # The block layout is by head group then by QKV part.
        grouped = w.reshape(a.parts,groups,a.o//groups,a.i).transpose(1,0,2,3).reshape(w.shape)
        lo += norm2*error_floor(grouped,groups,rank)**2
    return np.sqrt(err/total),np.sqrt(lo/total)


def audit(directory,seeds):
    import torch
    from wittrank import LanguageModel
    from wittrank.corpus import Corpus
    from examples.train import evaluate

    torch.set_num_threads(1)
    c = Corpus(directory/"shakespeare.txt")
    print("Posthoc: seed method charged_params rel_weight_error floor bpc ppl accuracy n")
    for seed in seeds:
        dense,alphabet = LanguageModel.load(directory/f"dense-{seed}.pt")
        assert alphabet == c.alphabet and max(dense.config.groups)==1

        def show(name,model,err=0.,bound=0.,cost=None):
            if cost is None:
                cost = sum(p.numel() for p in model.parameters())
            z = evaluate(model,c,"test")
            print(seed,name,cost,f"{err:.6f}",f"{bound:.6f}",
                  f"{z['bpc']:.6f}",f"{z['ppl']:.6f}",f"{z['acc']:.6f}",z["n"],flush=True)

        show("dense",dense)
        for g,r in [(2,0),(4,0),(4,4),(4,8),(4,16)]:
            approx = fit_model(dense,g,r)
            err,lo = stats(dense,approx,g,r)
            assert lo <= err + 1e-6
            show(f"g{g}r{r}",approx,err,lo)
            if g == 4 and r == 8:
                other,cost = control(dense,g,r)
                assert cost <= sum(p.numel() for p in approx.parameters())
                err,_ = stats(dense,other,g,r)
                show("pure-svd",other,err,err,cost)


def roundtrip(directory,seeds):
    """Decompose float32 exports when given just the learned basis and layout."""
    import torch
    from wittrank import LanguageModel
    from wittrank.corpus import Corpus

    c = Corpus(directory/"shakespeare.txt")
    print("Repack: seed max_weight_error max_logit_error changed_argmax n")
    with torch.no_grad():
        for seed in seeds:
            trained,alphabet = LanguageModel.load(directory/f"r8-{seed}.pt")
            assert alphabet == c.alphabet
            model,plans = fit_model(trained.dense(),4,8,basis=trained.rotation(),return_fits=True)
            worst = 0.
            changed = count = 0
            for src,prefix,target in c.batches("test"):
                ref = trained(src,prefix)
                got = model(src,prefix)
                worst = max(worst,(ref-got).abs().max().item())
                changed += (ref.argmax(-1)!=got.argmax(-1)).sum().item()
                count += target.numel()
            print(seed,max(p.relative_error for p in plans.values()),worst,changed,count)
            assert worst < 1e-3


if __name__=="__main__":
    p = ArgumentParser()
    p.add_argument("--synthetic-only",action="store_true")
    p.add_argument("--directory",type=Path,default=Path("dist"))
    p.add_argument("--seeds",type=int,nargs="+",default=[35,58,81])
    args = p.parse_args()
    synthetic()
    if not args.synthetic_only:
        audit(args.directory,args.seeds)
        if all((args.directory/f"r8-{s}.pt").exists() for s in args.seeds):
            roundtrip(args.directory,args.seeds)
