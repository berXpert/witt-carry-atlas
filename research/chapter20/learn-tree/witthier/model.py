"""Adapters for the earlier wittrank encoder and decoder."""
import copy
from dataclasses import replace

import torch
from witttree.model import projections
from witttree.recovery import RecoveredLM

from .ordered import OrderedProjection,fit_ordered
from .search import Hierarchy,discover,topologies


@torch.no_grad()
def moments(dense,batches):
    """Uncentered second moments of each projection input, pooling Q/KV calls."""
    sums,counts,handles = {},{},[]
    def collect(key):
        def observe(layer,args):
            x = args[0].detach().reshape(-1,layer.i).cpu().double()
            sums[key] = sums.get(key,0)+x.T@x
            counts[key] = counts.get(key,0)+len(x)
        return observe
    try:
        for j,name,p in projections(dense):
            handles.append(p.register_forward_pre_hook(collect(f"{j}.{name}")))
        for src,prefix in batches:
            dense(src,prefix)
    finally:
        for h in handles:
            h.remove()
    if len(sums)!=10 or not all(counts.values()):
        raise ValueError("supply at least one full calibration batch")
    return {k:sums[k]/counts[k] for k in sums}


class HierarchyLM(RecoveredLM):
    """Reorder each dense projection independently, keeping native activations."""
    def __init__(self,config,layout):
        super().__init__(config,layout)
        for i,name,p in list(projections(self)):
            bias = p.bias
            p.bias = None
            wrapper = OrderedProjection(p,Hierarchy.identity(p.i,p.o,p.g),bias)
            setattr(self.layers[i],name,wrapper)

    @classmethod
    @torch.no_grad()
    def from_dense(cls,dense,groups,budgets,*,method="learned",covariances=None,
                   seed=35,ridge=.01,global_factor=False):
        if max(dense.config.groups)!=1:
            raise ValueError("expected a dense source")
        if method not in ("learned","leaves","fixed","random","select","task","auto"):
            raise ValueError("invalid discovery method")
        if method in ("task","auto") and (covariances is None or global_factor):
            raise ValueError("task and auto require activation moments and choose their own factors")
        config = replace(dense.config,groups=tuple(groups),rank=tuple(budgets),rotation=1)
        fitted,layout = {},{}
        rng = torch.Generator().manual_seed(seed)
        for i,name,p in projections(dense):
            key = f"{i}.{name}"
            w = p.matrix()
            g,b = config.groups[i],config.ranks[i]
            c = covariances[key] if covariances is not None else None
            identity = Hierarchy.identity(p.i,p.o,g)
            if method=="random":
                perm = lambda n: tuple(torch.randperm(n,generator=rng).tolist())
                plan = Hierarchy(perm(p.o),perm(p.i),g)
            elif method=="fixed":
                plan = identity
            else:
                plan = discover(w,g,b,parts=p.parts,seed=seed,topology=method!="leaves")
            def fit(order,flat=global_factor):
                return fit_ordered(w,g,b,parts=p.parts,bias=p.bias,plan=order,covariance=c,ridge=ridge,
                                   global_factor=flat)
            if method in ("select","task","auto"):
                def error(candidate):
                    e = (w-candidate.matrix()).cpu().double()
                    return float(e.square().sum() if c is None else ((e@c.cpu().double())*e).sum())
                # Search the three four-leaf trees by actual calibration
                # error. Larger layouts keep the spectral-energy topology.
                orders = [identity,plan]
                if method in ("task","auto") and g==4 and b:
                    orders = [identity,*topologies(plan)]
                choices = [fit(order) for order in orders]
                if method=="auto" and b:
                    choices.extend([fit(identity,True),fit(plan,True)])
                layer = min(choices,key=error)
            else:
                layer = fit(plan)
            fitted[i,name] = layer
            layout[key] = layer.ranks
        with torch.random.fork_rng(devices=[]):
            model = cls(config,layout).to(dense.source_pos)
        for key in ("tokens","norms","readout","source_pos","target_pos"):
            setattr(model,key,copy.deepcopy(getattr(dense,key)))
        for (i,name),layer in fitted.items():
            setattr(model.layers[i],name,layer)
        return model.prepare()
