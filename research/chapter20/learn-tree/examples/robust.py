"""Blind fixed-noise probes with matched planted matrices and unseen targets."""
import json
from pathlib import Path

import numpy as np
import torch
from witttree import TreeProjection, levels

from examples.sketch import exact_nodes
from witthier.sketch import discover_order, fit_entries
from witthier.robust import discover_noisy, fit_noisy


class Reader:
    def __init__(self,matrix):
        self.matrix = matrix
        self.requests = 0
        self.seen = np.zeros_like(matrix,dtype=bool)

    def __call__(self,i,j):
        data = self.matrix[i,j]
        self.seen[i,j] = True
        self.requests += data.size
        return data


@torch.no_grad()
def run(seed,n=1024):
    torch.manual_seed(seed)
    hs = levels(n//8)
    p = TreeProjection(n,n,n//8,{h:1 for h in hs})
    for edge in p.edges.values():
        edge.up.normal_(std=len(hs)**-.5)
    labels = np.random.default_rng(seed+1000).permutation(n)
    clean = p.matrix()[labels][:,labels].double()
    epsilon = torch.randn((n,n),dtype=torch.double,generator=torch.Generator().manual_seed(seed+3000))
    epsilon *= clean.norm()/epsilon.norm()
    probes = torch.randn(16,n,dtype=torch.double,generator=torch.Generator().manual_seed(seed+2000))
    expected = probes@clean.T
    results = []
    for noise in (0.,.001,.01,.05,.1):
        matrix = clean+epsilon*noise
        for name in ("exact","robust","known"):
            reader = Reader(matrix.numpy())
            row = dict(width=n,seed=seed,relative_noise=noise,method=name)
            results.append(row)
            if name=="known":
                order = np.argsort(labels)
            elif name=="robust":
                order = discover_noisy(reader,n)
                assert reader.requests==32*n*len(hs)
            else:
                try:
                    order = discover_order(reader,n)
                except ValueError as error:
                    row.update(discovery=reader.requests,rejected=str(error))
                    print(seed,noise,name,"rejected",reader.requests)
                    continue
            row["discovery"] = reader.requests
            nodes = exact_nodes(order,labels,n,n//8)
            fitter = fit_entries if name=="exact" else fit_noisy
            model = fitter(reader,n,order=order,dtype=torch.float64)
            assert reader.requests-row["discovery"]==n*(8+(2 if name=="exact" else 10)*len(hs))
            predicted = model(probes)
            w = model(torch.eye(n,dtype=torch.double)).T
            unseen = torch.from_numpy(~reader.seen)
            row.update(fit=reader.requests-row["discovery"],distinct=int(reader.seen.sum()),
                       total_nodes=sum(hs),correct_nodes=sum(nodes),nodes=nodes,
                       relative_product=float((predicted-expected).norm()/expected.norm()),
                       relative_unseen=float((w-clean)[unseen].norm()/clean[unseen].norm()),
                       relative_unseen_noisy=float((w-matrix)[unseen].norm()/matrix[unseen].norm()))
            print(seed,noise,name,sum(nodes),row["distinct"],round(row["relative_product"],6),
                  round(row["relative_unseen"],6))
    return results


if __name__=="__main__":
    torch.set_num_threads(1)
    records = [r for s in (35,58,81,12,47,92) for r in run(s)]
    Path("results/robust.json").write_text(json.dumps(records,indent=2,allow_nan=False)+"\n")
