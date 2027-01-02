"""Correct an approximate hierarchical solve with original kernel products."""
import argparse
import json
from pathlib import Path
from statistics import median
from time import perf_counter

import numpy as np
import scipy
from scipy import fft, linalg
from scipy.sparse import linalg as sparse
import torch
from threadpoolctl import threadpool_limits

from wittprobe import peel
from wittalgebra import factorize
from wittalgebra.iterative import pcg, refine


RTOL = 1e-9
LIMIT = 5000
RIDGE = .01


def problem(n, kind):
    d = np.arange(n,dtype=np.float64)
    if kind == "stationary":
        terms = [(np.ones(n), np.exp(-(d/32.)**2))]
    elif kind == "varying":
        phase = 2*np.pi*d/257
        terms = [(.6+.4*np.sin(phase),np.exp(-(d/8.)**2)),
                 (.6+.4*np.cos(phase),np.exp(-(d/64.)**2))]
    else:
        raise ValueError("unknown kernel")
    native, reference = [], []
    circ = RIDGE
    for w,c in terms:
        col = np.concatenate([c,[0.],c[-1:0:-1]])
        native.append((torch.from_numpy(w),torch.fft.rfft(torch.from_numpy(col))))
        reference.append((w,fft.rfft(col)))
        periodic = c[np.minimum(np.arange(n),n-np.arange(n))]
        circ = circ + np.mean(w**2)*fft.rfft(periodic).real
    assert circ.min() > 0
    def apply(x):
        y = RIDGE*x
        for w,s in native:
            y += w*torch.fft.irfft(torch.fft.rfft(w*x,n=2*n)*s)[...,:n]
        return y
    def numpy_apply(x):
        y = RIDGE*x
        for w,s in reference:
            y += w*fft.irfft(fft.rfft(w*x,n=2*n)*s)[...,:n]
        return y
    def circulant(x):
        return fft.irfft(fft.rfft(x)/circ)
    def dense():
        a = np.eye(n)*RIDGE
        for w,c in terms:
            a += w[:,None]*linalg.toeplitz(c)*w
        return a
    return apply,numpy_apply,circulant,dense,terms[0][1]+RIDGE*(d==0)


def baseline(n,op,b,pre=None):
    def solve():
        calls = 0
        def mv(x):
            nonlocal calls
            calls += 1
            return op(x)
        a = sparse.LinearOperator((n,n),mv,dtype=np.float64)
        m = None if pre is None else sparse.LinearOperator((n,n),pre,dtype=np.float64)
        y,info = sparse.cg(a,b,M=m,rtol=RTOL,atol=0.,maxiter=LIMIT)
        if info:
            raise RuntimeError(f"SciPy failed to converge {info}")
        return y,calls
    return solve

def timed(fn, repeats):
    fn()
    elapsed = []
    for _ in range(repeats):
        t = perf_counter()
        out = fn()
        elapsed.append(1e3*(perf_counter()-t))
    return out, elapsed


@torch.no_grad()
def run(n,kind,seed,repeats):
    apply,ref,circ,dense,col = problem(n,kind)
    b = np.random.default_rng(1000+seed).normal(size=n)
    scale = np.linalg.norm(b)
    rhs = torch.from_numpy(b)
    np.testing.assert_allclose(apply(rhs).numpy(),ref(b),atol=1e-12,rtol=1e-12)
    row = dict(n=n,kind=kind,seed=seed)
    t = perf_counter()
    model = peel(apply,n,leaf=32,symmetric=True,max_rank=24,rtol=1e-7,seed=seed)
    row.update(discover_ms=(perf_counter()-t)*1e3, probes=model.report["forward"],
               max_mv_error=model.report["max_relative_error"],
               max_ranks=[max(r) for r in model.ranks.values()],
               model_bytes=sum(a.numel()*a.element_size() for a in model.state_dict().values()))
    t = perf_counter()
    factor = factorize(model)
    row.update(factor_ms=(perf_counter()-t)*1e3, factor_bytes=factor.nbytes)
    methods = {
        "direct_fit":lambda:factor.solve(rhs),
        "refine":lambda:refine(apply,rhs,factor.solve,rtol=RTOL),
        "pcg":lambda:pcg(apply,rhs,preconditioner=factor.solve,rtol=RTOL),
        "torch_cg":lambda:pcg(apply,rhs,rtol=RTOL,maxiter=LIMIT),
        "scipy_cg":baseline(n,ref,b),
        "scipy_circulant":baseline(n,ref,b,circ),
    }
    if kind == "stationary":
        methods["solve_toeplitz"] = lambda:linalg.solve_toeplitz(col,b)
    truth = None
    if n <= 4096:
        t = perf_counter()
        a = dense()
        row["dense_build_ms"] = 1e3*(perf_counter()-t)
        np.testing.assert_allclose(a@b,ref(b),atol=1e-12,rtol=1e-12)
        t = perf_counter()
        chol = linalg.cho_factor(a,lower=True,overwrite_a=True,check_finite=False)
        row["cho_factor_ms"] = 1e3*(perf_counter()-t)
        def cholesky():
            y = linalg.solve_triangular(chol[0],b,lower=True,check_finite=False)
            return linalg.solve_triangular(chol[0],y,lower=True,trans=1,check_finite=False)
        methods["cholesky"] = cholesky
        truth = cholesky()
        del a
    results = {}
    names = list(methods)
    offset = seed%len(names)
    for name in names[offset:]+names[:offset]:
        y,elapsed = timed(methods[name],repeats)
        stats = dict(ms=median(elapsed),samples_ms=elapsed)
        if name in ("torch_cg","pcg","refine"):
            assert y.converged
            stats.update(products=y.products,iterations=y.iterations,inverses=y.inverses)
            answer = y.x.numpy()
        elif name.startswith("scipy_"):
            answer,calls = y
            stats.update(products=calls,iterations=calls)
        elif name == "direct_fit":
            stats.update(fitted_residual=float((model(y)-rhs).norm()/scale))
            answer = y.numpy()
        else:
            answer = y
        stats.update(residual=float(np.linalg.norm(ref(answer)-b)/scale))
        if truth is not None:
            stats["solution_error"] = float(np.linalg.norm(answer-truth)/np.linalg.norm(truth))
        if name != "direct_fit":
            assert stats["residual"] < RTOL*1.05, (name,stats)
        results[name] = stats
    row["methods"] = results
    print(n,kind,seed,"setup",round(row["discover_ms"]+row["factor_ms"],2),
          {name:round(record["ms"],2) for name,record in results.items()},flush=True)
    return row


@torch.no_grad()
def cutoff(seed):
    n = 1024
    apply,_,_,_,_ = problem(n,"stationary")
    b = torch.from_numpy(np.random.default_rng(1000+seed).normal(size=n))
    records = []
    for tol in (1e-3,1e-5,1e-7,1e-9,1e-11):
        model = peel(apply,n,leaf=32,symmetric=True,max_rank=24,rtol=tol,seed=seed)
        _,info = torch.linalg.cholesky_ex(model(torch.eye(n,dtype=b.dtype)))
        f = factorize(model)
        record = dict(n=n,seed=seed,rtol=tol,spd=not bool(info),
                      probes=model.report["forward"],max_mv_error=model.report["max_relative_error"],
                      bytes=f.nbytes,direct_residual=float((apply(f.solve(b))-b).norm()/b.norm()))
        result = refine(apply,b,f.solve,rtol=RTOL)
        record.update(refinements=result.iterations,converged=result.converged,
                      refined_residual=result.relative_residual)
        if not info:
            out = pcg(apply,b,preconditioner=f.solve,rtol=RTOL)
            record.update(pcg_iterations=out.iterations,pcg_residual=out.relative_residual)
        records.append(record)
    return records


@torch.no_grad()
def budget(seed,repeats):
    n = 16384
    apply,ref,_,_,_ = problem(n,"varying")
    b = np.random.default_rng(1000+seed).normal(size=n)
    rhs = torch.from_numpy(b)
    records = []
    for tol in (1e-5,1e-7,1e-9,1e-11,1e-13):
        t = perf_counter()
        model = peel(apply,n,leaf=32,symmetric=True,max_rank=24,rtol=tol,seed=seed)
        f = factorize(model)
        setup = (perf_counter()-t)*1e3
        direct,raw = timed(lambda:f.solve(rhs),repeats)
        result,elapsed = timed(lambda:refine(apply,rhs,f.solve,rtol=RTOL),repeats)
        residual = float(np.linalg.norm(ref(result.x.numpy())-b)/np.linalg.norm(b))
        record = dict(n=n,seed=seed,rtol=tol,setup_ms=setup,
                      probes=model.report["forward"],max_mv_error=model.report["max_relative_error"],
                      bytes=f.nbytes,direct_residual=float(np.linalg.norm(ref(direct.numpy())-b)/np.linalg.norm(b)),
                      raw_ms=median(raw),raw_samples=raw,refinements=result.iterations,converged=result.converged,
                      refined_residual=residual,refined_ms=median(elapsed),refined_samples=elapsed)
        records.append(record)
        print(seed,tol,round(setup,2),result.iterations,round(median(elapsed),2),residual)
    return records


def summary(data):
    for n in sorted({r["n"] for r in data["cases"]}):
        for family in ("stationary","varying"):
            rows = [r for r in data["cases"] if r["n"]==n and r["kind"]==family]
            print(n,family,"discovery+factor ms",median(r["discover_ms"]+r["factor_ms"] for r in rows),
                  "bytes",median(r["factor_bytes"] for r in rows),
                  "probes",[r["probes"] for r in rows])
            for name in sorted(rows[0]["methods"]):
                methods = [r["methods"][name] for r in rows]
                print(name,round(median(m["ms"] for m in methods),3),
                      [m.get("iterations","-") for m in methods],"%.3g"%max(m["residual"] for m in methods))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--widths",nargs="+",type=int,default=[4096,8192,16384])
    parser.add_argument("--seeds",nargs="+",type=int,default=[35,58,81])
    parser.add_argument("--repeats",type=int,default=5)
    parser.add_argument("--report",action="store_true")
    parser.add_argument("--budget",action="store_true",help="separate 16384-wide tolerance sweep")
    args = parser.parse_args()
    path = Path("results/iterative.json")
    if args.budget:
        torch.set_num_threads(1)
        with threadpool_limits(1):
            records = [r for s in args.seeds for r in budget(s,args.repeats)]
            Path("results/iterative-budget.json").write_text(json.dumps(records,indent=2,allow_nan=False)+"\n")
    elif args.report:
        summary(json.loads(path.read_text()))
    else:
        torch.set_num_threads(1)
        with threadpool_limits(1):
            out = dict(torch=str(torch.__version__),numpy=np.__version__,scipy=scipy.__version__,
                       threads=1,rtol=RTOL,ridge=RIDGE,limit=LIMIT,repeats=args.repeats,
                       cutoff=[c for s in args.seeds for c in cutoff(s)],cases=[])
            for n in args.widths:
                for family in ("stationary","varying"):
                    for s in args.seeds:
                        out["cases"].append(run(n,family,s,args.repeats))
            path.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
            summary(out)
