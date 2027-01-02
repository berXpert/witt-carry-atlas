"""Blind paired-leaf and topology discovery with independently shuffled axes."""
import json
from pathlib import Path

import torch
from witttree import TreeProjection,TreeSVD

from witthier import Hierarchy,discover,regroup


def trial(seed,parts,kind):
    torch.manual_seed(seed)
    i,o,g = 128,96,8
    ranks = {2:2,4:1,8:1}
    p = TreeProjection(i,o,g,ranks,parts=parts).double()
    p.blocks.normal_()
    for key,edge in p.edges.items():
        h = int(key)
        edge.down.normal_()
        edge.up.normal_(std=(.04 if kind!="weak" else .32)/ranks[h]**.5)
    w = p.matrix()
    if kind=="iid":
        w.normal_()
    if kind=="noisy":
        w += .01*torch.randn_like(w)
    # Independent row and column orders, the same row order in each part.
    labels = Hierarchy(tuple(torch.randperm(o).tolist()),tuple(torch.randperm(i).tolist()),g)
    w = labels.reorder(w)
    plan = discover(w,g,4,parts=parts,seed=seed+1000,topology=False)
    order = regroup(w,plan,4,parts=parts)
    def error(tree):
        return TreeSVD(tree.reorder(w),g,parts=parts).relative_error(4)
    def matches(tree,h):
        row = torch.tensor(labels.rows)[list(tree.rows)].reshape(h,-1)//(o//h)
        col = torch.tensor(labels.cols)[list(tree.cols)].reshape(h,-1)//(i//h)
        both = torch.cat((row,col),1)
        return int((both==both[:,:1]).all(1).sum())
    truth = Hierarchy(tuple(torch.tensor(labels.rows).argsort().tolist()),
                      tuple(torch.tensor(labels.cols).argsort().tolist()),g)
    row = dict(seed=seed,parts=parts,kind=kind,shuffled=error(Hierarchy.identity(i,o,g)),
               recursive=error(plan),learned=error(order),planted=error(truth),
               matched=[matches(order,h) for h in (2,4,8)])
    assert row["learned"]<=row["recursive"]+1e-10
    return row


if __name__=="__main__":
    torch.set_num_threads(1)
    with torch.no_grad():
        data = [trial(s,p,k) for k in ("strong","noisy","weak","iid")
                for p in (1,3) for s in (35,58,81)]
    for r in data:
        print(r["kind"],r["parts"],r["seed"],r["matched"],
              *(f"{r[key]:.5g}" for key in ("shuffled","recursive","learned","planted")))
    Path("results/partitions.json").write_text(json.dumps(data,indent=2)+"\n")
