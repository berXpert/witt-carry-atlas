"""Blind recovery from the same nonzero random sibling factors as rank-tree."""
import argparse
import gc
import json
import sys
from pathlib import Path
from statistics import median
from time import perf_counter

import numpy as np
import torch
from witttree import TreeProjection, TreeSVD, levels
from witthier.sketch import discover_axes, discover_order, discover_partition, fit_entries


class Oracle:
    """Generate only requested entries, with no dense matrix at large sizes."""
    def __init__(self, model, labels):
        self.indices = labels  # external -> true internal
        self.leaf = model.bi
        self.cols = model.blocks[:, 0].numpy()
        edges = list(model.edges.values())[::-1]
        self.u = np.stack([e.up.numpy().ravel() for e in edges])
        self.v = np.stack([e.down.numpy().ravel() for e in edges])
        self.requests = 0
        self.seen = np.zeros((model.i,model.i),bool) if model.i<=512 else None

    def __call__(self, rows, cols):
        i,j = np.broadcast_arrays(self.indices[rows], self.indices[cols])
        self.requests += i.size
        if self.seen is not None:
            self.seen[rows, cols] = True
        # Bit length of XOR on leaf IDs is distance from the leaves.
        level = np.frexp((i//self.leaf) ^ (j//self.leaf))[1]-1
        w = self.u[level, i] * self.v[level, j]
        same = level < 0
        a,b = i[same], j[same]
        w[same] = self.cols[a//self.leaf, a%self.leaf, b%self.leaf]
        return w


def timing(f):
    f()
    samples = []
    for _ in range(9):
        start = perf_counter()
        f()
        samples.append(1000*(perf_counter()-start))
    return median(samples)


def exact_nodes(order, labels, width, groups):
    result = []
    for h in levels(groups):
        ids = labels[order].reshape(h, -1)//(width//h)
        result.append(int((ids.max(1) == ids.min(1)).sum()))
    return result


@torch.no_grad()
def run(d,seed,infer=False,axes=False):
    leaf = 8
    groups = d//leaf
    torch.manual_seed(seed)
    p = TreeProjection(d,d,groups,{h:1 for h in levels(groups)})
    for e in p.edges.values():
        e.up.normal_(std=len(p.edges)**-.5)
    # Independent uniform relabeling. The solver receives only oracle access.
    labels = np.random.default_rng(seed+1000).permutation(d)
    oracle = Oracle(p,labels)
    columns = None
    if axes:
        shuffle = np.random.default_rng(seed+3000).permutation(d)
        def callback(i,j):
            return oracle(i,shuffle[j])
    else:
        callback = oracle
    start = perf_counter()
    if axes:
        order,columns,detected = discover_axes(callback,d)
        assert detected == leaf
    elif infer:
        order, detected = discover_partition(oracle,d)
        assert detected == leaf
    else:
        order = discover_order(oracle,d,leaf)
    discover_s = perf_counter()-start
    requests = oracle.requests
    start = perf_counter()
    fitted = fit_entries(callback,d,leaf,order=order,columns=columns)
    fit_s = perf_counter()-start
    fit_requests = oracle.requests-requests
    hs = levels(groups)
    assert requests == (10 if axes else 6)*d*(len(hs)+int(infer or axes)) and fit_requests == d*(2*len(hs)+leaf)
    recovered = exact_nodes(order,labels,d,groups)
    assert tuple(recovered) == hs
    wrong = exact_nodes(np.arange(d),labels,d,groups)
    assert sum(wrong) < sum(hs)
    count = sum(v.numel() for v in fitted.parameters())
    assert count == fit_requests
    result = dict(width=d, seed=seed, leaf=leaf, levels=len(hs),
                  discovery_entries=requests, fit_entries=fit_requests,
                  request_fraction=oracle.requests/(d*d),
                  recovered_nodes=recovered, expected_nodes=list(hs),
                  original_order_nodes=wrong, discovery_s=discover_s, fit_s=fit_s,
                  coefficient_bytes=4*count, index_bytes=fitted.order.numel()*8,
                  dense_bytes=4*d*d)
    if infer or axes:
        result['inferred_leaf'] = detected
    if axes:
        result['index_bytes'] *= 2
        result['column_nodes'] = exact_nodes(columns,labels[shuffle],d,groups)
        assert tuple(result['column_nodes']) == hs
    idx = torch.from_numpy(labels)
    inverse = torch.argsort(torch.from_numpy(labels[shuffle]) if axes else idx)
    if d<=512:
        # Exact dense oracle check and the best same-rank rectangle SVD fits
        # for both orders. The older fitter can also reallocate the budget.
        w = p.matrix().index_select(0,idx).index_select(1,torch.from_numpy(labels[shuffle]) if axes else idx)
        unseen = torch.from_numpy(~oracle.seen)
        f = fitted(torch.eye(d)).T
        result['unseen_entries'] = int(unseen.sum())
        result['unseen_rel_fro'] = float((f-w)[unseen].norm()/w[unseen].norm())
        assert result['unseen_entries'] and result['unseen_rel_fro'] < 1e-6
        a = np.arange(d)
        torch.testing.assert_close(torch.from_numpy(callback(a[:,None],a[None,:])),w,
                                   rtol=0,atol=0)
        reference = TreeSVD(w,groups)
        fixed = reference.project({h:1 for h in hs})
        result["wrong_order_fixed_rel_fro"] = float((fixed.matrix()-w).norm()/w.norm())
        result["wrong_order_optimal_rel_fro"] = reference.relative_error(len(hs))
        result["recovered_rel_fro"] = float((f-w).norm()/w.norm())
        if infer:
            cols = np.random.default_rng(seed+3000).permutation(d)
            try:
                discover_partition(lambda i,j:w.numpy()[i,cols[j]],d)
                result["independent_permutations_rejected"] = False
            except ValueError:
                result["independent_permutations_rejected"] = True
            assert result["independent_permutations_rejected"]
        for tag,noise in (("iid",1.),("noisy",.001)):
            eps = torch.randn_like(w)
            control = eps if tag=="iid" else w+eps*(noise*w.norm()/eps.norm())
            try:
                if axes:
                    discover_axes(lambda i,j:control.numpy()[i,j],d)
                else:
                    discover_order(lambda i,j:control.numpy()[i,j], d, leaf)
                result[tag+"_rejected"] = False
            except ValueError:
                result[tag+"_rejected"] = True
            assert result[tag+"_rejected"]
    del oracle
    gc.collect()
    g = torch.Generator().manual_seed(seed+2000)
    errors = []
    for _ in range(5):
        x = torch.randn(d, generator=g)
        expected = p(x.index_select(0,inverse)).index_select(0,idx)
        observed = fitted(x)
        err = float((observed-expected).double().norm()/expected.double().norm())
        assert err < 1e-5
        errors.append(err)
    result["heldout_relative_l2"] = errors
    result["known_order_ms"] = timing(lambda:p(x))
    result["discovered_order_ms"] = timing(lambda:fitted(x))
    import resource
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    result["cumulative_peak_rss_bytes"] = rss*(1 if sys.platform=="darwin" else 1024)
    print(d,seed,round(discover_s,3),round(fit_s,3),sum(recovered),max(errors),
          result["known_order_ms"],result["discovered_order_ms"],flush=True)
    return result


if __name__=="__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--sizes", type=int,nargs="+",default=[512,4096,65536,1048576])
    cli.add_argument("--seeds", type=int,nargs="+",default=[35,58,81])
    cli.add_argument("--infer", action="store_true", help="infer depth without a given leaf size")
    cli.add_argument("--axes", action="store_true", help="infer both input and output orders")
    args = cli.parse_args()
    if args.axes and args.infer:
        cli.error("--axes already infers the depth")
    torch.set_num_threads(1)
    rows = []
    for d in args.sizes:
        for seed in args.seeds:
            rows.append(run(d,seed,args.infer,args.axes))
    path = "results/sketch-inferred.json" if args.infer else "results/sketch.json"
    if args.axes:
        path = "results/sketch-axes.json"
    Path(path).write_text(json.dumps(rows,indent=2)+"\n")
