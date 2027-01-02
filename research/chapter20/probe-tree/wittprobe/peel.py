"""Randomized peeling of a balanced tree from batched operator products.

Inputs are CPU torch row batches. The callback applies A to each row as
a column vector, returning x @ A.T. Supply an explicit transpose product
for nonsymmetric operators. See PEEL.md for assumptions and query costs.
"""
import math
from operator import index

import torch
from torch import nn
from witttree import levels


class _Bucket(nn.Module):
    """All pairs of one rank within a level and direction."""
    def __init__(self, ids, left, right):
        super().__init__()
        self.register_buffer("pairs",ids)
        self.left = nn.Parameter(left.contiguous())
        self.right = nn.Parameter(right.contiguous())

    def forward(self,x,reverse=False):
        l,r = (self.right,self.left) if reverse else (self.left,self.right)
        # x is [pairs, batch, child width].
        selected = x.index_select(0,self.pairs)
        return torch.bmm(torch.bmm(selected,r),l.transpose(1,2))


class _Level(nn.Module):
    def __init__(self,h,symmetric,directions):
        super().__init__()
        self.h = h
        self.symmetric = symmetric
        self.directions = nn.ModuleList(nn.ModuleList(d) for d in directions)

    def forward(self,x,transpose=False):
        # Each direction uses disjoint output coordinates. Reverse edges
        # reuse the same two factors for a self-adjoint operator.
        n = x.shape[-1]
        z = x.reshape(-1,self.h//2,2,n//self.h).permute(2,1,0,3)
        result = torch.zeros_like(z)
        for d,buckets in enumerate(self.directions):
            i = (1-d) if transpose else d
            for block in buckets:
                result[1-i].index_copy_(0,block.pairs,block(z[i],transpose))
                if self.symmetric:
                    result[i].index_copy_(0,block.pairs,block(z[1-i],not transpose))
        return result.permute(2,1,0,3).reshape_as(x)


class Peeled(nn.Module):
    """Trainable tree. Symmetric models share opposite edges and tie leaf entries."""
    def __init__(self,leaves,edges,symmetric,report):
        super().__init__()
        self.leaves = nn.Parameter(leaves.contiguous())
        self.edges = nn.ModuleList(edges)
        self.symmetric = symmetric
        self.width = leaves.shape[0]*leaves.shape[1]
        self.report = report

    @property
    def ranks(self):
        """Rank indexed by each sending child (recipient is child XOR 1)."""
        out = {}
        for layer in self.edges:
            profile = [0]*layer.h
            for d,buckets in enumerate(layer.directions):
                for block in buckets:
                    for j in block.pairs.tolist():
                        profile[2*j+d] = block.left.size(-1)
                        if self.symmetric:
                            profile[2*j+1] = block.left.size(-1)
            out[layer.h] = tuple(profile)
        return out

    def forward(self,x,*,transpose=False):
        if not x.ndim or x.shape[-1]!=self.width:
            raise ValueError("incorrect input width")
        g,b,_ = self.leaves.shape
        w = self.leaves
        if self.symmetric:
            w = (w+w.transpose(1,2))*.5
        v = x.reshape(-1,g,b).transpose(0,1)
        y = torch.bmm(v,w if transpose else w.transpose(1,2))
        y = y.transpose(0,1).reshape_as(x)
        for layer in self.edges:
            y = y+layer(x,transpose)
        return y

    @torch.no_grad()
    def to_projection(self):
        """Export to a witttree layer, zero-padding each level to its maximum rank.

        This consumes extra coefficient storage and allows use of the original
        execution path, including Metal packing after a cast to float32.
        The copy is independent, with no tying constraints on later training.
        """
        from witttree import TreeProjection
        g = self.leaves.size(0)
        layout = {h:max(profile) for h,profile in self.ranks.items()}
        with torch.random.fork_rng(devices=[]):
            m = TreeProjection(self.width,self.width,g,layout).to(self.leaves)
        leaf = self.leaves
        m.blocks[:,0].copy_((leaf+leaf.transpose(1,2))*.5 if self.symmetric else leaf)
        for layer in self.edges:
            if not layout[layer.h]:
                continue
            edge = m.edges[str(layer.h)]
            edge.down.zero_()
            for d,buckets in enumerate(layer.directions):
                for block in buckets:
                    src = 2*block.pairs+d
                    dst = src^1
                    r = block.left.size(-1)
                    edge.down[src,:r] = block.right.transpose(1,2)
                    edge.up[dst,0,:,:r] = block.left
                    if self.symmetric:
                        edge.down[dst,:r] = block.left.transpose(1,2)
                        edge.up[src,0,:,:r] = block.right
        return m

    def save(self,path):
        """Save fitted state and probe statistics. Statistics describe the initial fit."""
        torch.save(dict(state=self.state_dict(),symmetric=self.symmetric,
                        report=self.report),path)

    @classmethod
    def load(cls,path):
        checkpoint = torch.load(path,map_location="cpu",weights_only=True)
        state = checkpoint["state"]
        sym = checkpoint["symmetric"]
        edges = []
        for j,h in enumerate(levels(state["leaves"].size(0))):
            directions = []
            for d in range(1 if sym else 2):
                buckets = []
                while True:
                    key = f"edges.{j}.directions.{d}.{len(buckets)}."
                    if key+"pairs" not in state:
                        break
                    buckets.append(_Bucket(state[key+"pairs"],state[key+"left"],state[key+"right"]))
                directions.append(buckets)
            edges.append(_Level(h,sym,directions))
        model = cls(state["leaves"],edges,sym,checkpoint["report"])
        model.load_state_dict(state)
        return model


def _rank(s,rtol,atol):
    return (s>torch.maximum(s[:,:1]*rtol,atol)).sum(-1)


def _edge_buckets(left,right,ranks):
    buckets = []
    for r in torch.unique(ranks).tolist():
        if r:
            ids = torch.nonzero(ranks==r,as_tuple=True)[0]
            buckets.append(_Bucket(ids,left[ids,:,:r],right[ids,:,:r]))
    return buckets


@torch.no_grad()
def peel(apply,width,leaf=8,*,symmetric=False,adjoint=None,max_rank=16,
         rtol=1e-9,atol=0.,seed=35,dtype=torch.float64,oversample=2,
         verify=4,max_error=None):
    """Discover ranks and fit an operator in known dyadic coordinates.

    apply(x) must return CPU floating x @ A.T with the same shape and
    dtype as x. For symmetric=True no adjoint is used. Otherwise supply
    adjoint(x) returning x @ A. max_rank is a per-rectangle search cap.
    rtol and atol set local singular-value cutoffs. The held-out residual
    is an empirical check, not a global error bound. Set max_error to
    reject a fit exceeding a relative residual on any validation probe.
    """
    n,b,cap = index(width),index(leaf),index(max_rank)
    extra,check = index(oversample),index(verify)
    if n<2 or b<1 or n%b or cap<1 or extra<1 or check<0:
        raise ValueError("invalid width, leaf size, rank cap or probe counts")
    hs = levels(n//b)
    if not callable(apply) or not isinstance(symmetric,bool):
        raise ValueError("expected a product callback and explicit boolean symmetry")
    if (symmetric and adjoint is not None) or (not symmetric and not callable(adjoint)):
        raise ValueError("choose symmetric=True or supply an explicit adjoint")
    if dtype not in (torch.float32,torch.float64):
        raise ValueError("use float32 or float64 on CPU")
    if not 0<=rtol<1 or not math.isfinite(atol) or atol<0:
        raise ValueError("invalid singular-value tolerances")
    if max_error is not None and (not check or max_error<0 or not math.isfinite(max_error)):
        raise ValueError("a nonnegative max_error requires held-out probes")
    rng = torch.Generator().manual_seed(index(seed))
    eps = torch.finfo(dtype).eps
    edges = []
    report = dict(forward=0,adjoint=0,forward_calls=0,adjoint_calls=0,
                  holdout=check,max_rank=cap,rtol=float(rtol),atol=float(atol),
                  oversample=extra,seed=index(seed),directions=[])

    def query(x,transpose=False):
        trans = transpose and not symmetric
        name = "adjoint" if trans else "forward"
        report[name] += len(x)
        report[name+"_calls"] += 1
        raw = (adjoint if trans else apply)(x)
        if (not isinstance(raw,torch.Tensor) or raw.shape!=x.shape or
                raw.dtype!=dtype or raw.device.type!="cpu" or not torch.isfinite(raw).all()):
            raise ValueError("invalid product shape, device, dtype or nonfinite value")
        return raw

    def residual(x,transpose=False):
        y = query(x,transpose).clone()
        for layer in edges:
            y.sub_(layer(x,transpose))
        return y

    def direction(h,d):
        size = n//h
        limit = min(size,cap+extra)
        start = min(limit,extra+2)
        samples = torch.empty(h//2,size,0,dtype=dtype)
        floor = torch.zeros(h//2,1,dtype=dtype)
        while True:
            k = samples.size(-1)
            target = min(limit,max(start,2*k))
            v = torch.zeros(target-k,h//2,2,size,dtype=dtype)
            v[:,:,d].normal_(generator=rng)
            x = v.flatten(1)
            y = query(x).clone()
            # Guard against cancellation in otherwise zero interactions.
            scale = y.reshape_as(v).square().sum((0,2,3)).sqrt()/math.sqrt(target-k)
            floor = torch.maximum(floor,scale[:,None]*eps*(24+16*math.sqrt(n)))
            for layer in edges:
                y.sub_(layer(x))
            block = y.view_as(v)[:,:,1-d].permute(1,2,0)
            samples = torch.cat((samples,block),dim=2)
            q,s,_ = torch.linalg.svd(samples,full_matrices=False)
            rank = _rank(s/math.sqrt(target),rtol,floor+atol)
            largest = int(rank.max())
            if largest<=target-extra or target==limit:
                break
        info = dict(children=h,source_parity=d,range_probes=target,
                    reverse_probes=largest,sampled_max=largest,
                    over_cap=int((rank>cap).sum()))
        report["directions"].append(info)
        if not largest:
            return []
        q = q[:,:,:largest]
        v = torch.zeros(largest,h//2,2,size,dtype=dtype)
        v[:,:,1-d] = q.permute(2,0,1)
        y = residual(v.flatten(1),transpose=True)
        rev = y.view_as(v)[:,:,d].permute(1,2,0)
        u,s,vh = torch.linalg.svd(rev,full_matrices=False)
        # If one sibling has a smaller range, its padded columns of Q
        # can be arbitrary. Re-test each projected block independently.
        keep = _rank(s,rtol,floor+atol)
        info["over_cap"] = max(info["over_cap"],int((keep>cap).sum()))
        root = s.sqrt()[:,None,:]
        left = torch.bmm(q,vh.transpose(1,2))*root
        return _edge_buckets(left,u*root,keep.clamp_max(cap))

    for h in hs:
        directions = [direction(h,0)]
        if not symmetric:
            directions.append(direction(h,1))
        edges.append(_Level(h,symmetric,directions))

    # The shared identity excites every remaining diagonal leaf in parallel.
    identity = torch.eye(b,dtype=dtype).repeat(1,n//b)
    diagonal = residual(identity).reshape(b,n//b,b).permute(1,2,0)
    model = Peeled(diagonal,edges,symmetric,report)
    report["fit_forward"] = report["forward"]
    if check:
        x = torch.randn(check,n,dtype=dtype,generator=rng)
        expected = query(x)
        delta = (model(x)-expected).norm(dim=1)
        norm = expected.norm(dim=1)
        ratio = delta/norm.clamp_min(torch.finfo(dtype).tiny)
        report["max_relative_error"] = float(ratio.max())
        report["relative_error"] = float(delta.norm()/norm.norm().clamp_min(torch.finfo(dtype).tiny))
        if max_error is not None and not report["max_relative_error"]<=max_error:
            raise ValueError("held-out product error exceeded max_error")
    return model
