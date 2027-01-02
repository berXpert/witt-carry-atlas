"""Simultaneous orthogonal multiscale reduction of aligned tree operators.

The same active directions are used for input and output. Their orthogonal
complement is local to the node. A new operation only changes small blocks.
"""
from dataclasses import dataclass
import math
from operator import index

import torch
from wittalgebra import snapshot
from wittalgebra.algebra import _align

from .uniform import Uniform


def _size(x):
    return x.numel()*x.element_size()


def _swap(x):
    return x.reshape(-1,2,*x.shape[1:]).flip(1).flatten(0,1)


@dataclass(frozen=True,eq=False)
class SharedBasis:
    """Transforms are ordered from leaves to root. Keep these tensors fixed."""
    order: torch.Tensor
    transforms: tuple
    ranks: tuple

    @property
    def nbytes(self):
        return _size(self.order)+sum(map(_size,self.transforms))

    def encode(self,x):
        if (x.ndim==0 or x.shape[-1]!=len(self.order) or x.device.type!="cpu"
                or x.dtype!=self.transforms[0].dtype):
            raise ValueError("expected matching precision CPU rows of the fitted width")
        batch = x.reshape(-1,len(self.order))
        v = batch.index_select(1,self.order).T
        pieces = []
        for q,k in zip(self.transforms,self.ranks):
            z = q.mT @ v.reshape(*q.shape[:2],len(batch))
            pieces.append(z[:,k:])
            v = z[:,:k]
        return (*pieces,v.reshape(1,-1,len(batch)))

    def decode(self,pieces):
        v = pieces[-1]
        for q,detail in zip(reversed(self.transforms),reversed(pieces[:-1])):
            a = v.reshape(len(q),-1,v.size(-1))
            v = q @ torch.cat((a,detail),dim=1)
        y = v.reshape(len(self.order),-1).T
        return y.new_empty(y.shape).index_copy_(1,self.order,y)


@dataclass(frozen=True,eq=False)
class Reduced:
    """An operator in one shared basis, with one bank of blocks per scale."""
    basis: SharedBasis
    blocks: tuple

    @property
    def nbytes(self):
        return self.basis.nbytes+self.coefficient_bytes

    @property
    def coefficient_bytes(self):
        return sum(map(_size,self.blocks))

    @property
    def T(self):
        return Reduced(self.basis,tuple(b.mT for b in self.blocks))

    def __call__(self,x):
        inputs = self.basis.encode(x)
        parts = tuple(a@v for a,v in zip(self.blocks,inputs))
        return self.basis.decode(parts).reshape_as(x)

    def _pair(self,other,op):
        if not isinstance(other,Reduced) or other.basis is not self.basis:
            raise ValueError("fit both operators in one shared basis")
        return Reduced(self.basis,tuple(op(a,b) for a,b in zip(self.blocks,other.blocks)))

    def __matmul__(self,other):
        return self._pair(other,torch.matmul)

    def __add__(self,other):
        return self._pair(other,torch.add)

    def __sub__(self,other):
        return self._pair(other,torch.sub)

    def shifted(self,scalar):
        if not math.isfinite(scalar):
            raise ValueError("expected a finite shift")
        return Reduced(self.basis,tuple(b+scalar*torch.eye(b.shape[1],dtype=b.dtype)
                                        for b in self.blocks))

    def inverse(self):
        result = []
        for b in self.blocks:
            if b.shape[1]==1:
                inv = b.reciprocal()
            elif b.shape[1]==0:
                inv = b
            else:
                inv,info = torch.linalg.inv_ex(b)
                if info.any():
                    raise ValueError("singular block in inverse")
            if not torch.isfinite(inv).all():
                raise ValueError("nonfinite inverse, check singular blocks")
            result.append(inv)
        return Reduced(self.basis,tuple(result))

    def state_dict(self):
        """Standalone representation, suitable for torch.load(weights_only=True)."""
        return dict(format=1,order=self.basis.order,transforms=self.basis.transforms,
                    ranks=self.basis.ranks,blocks=self.blocks)

    @classmethod
    def from_state_dict(cls,state):
        """Restore one compiled operator. Keep the supplied tensors fixed."""
        order = state["order"]
        qs = tuple(state["transforms"])
        ranks = tuple(map(index,state["ranks"]))
        blocks = tuple(state["blocks"])
        n = order.numel()
        if (state["format"]!=1 or not qs or len(qs)!=len(ranks) or len(blocks)!=len(qs)+1
                or order.dtype!=torch.long or order.device.type!="cpu" or order.ndim!=1
                or not torch.equal(order.sort().values,torch.arange(n))):
            raise ValueError("invalid version, order or number of levels")
        dtype = qs[0].dtype
        if dtype not in (torch.float32,torch.float64) or any(
                x.device.type!="cpu" or x.dtype!=dtype or not torch.isfinite(x).all()
                for x in (*qs,*blocks)):
            raise ValueError("invalid coefficients")
        h = 1<<len(qs)
        if n%h:
            raise ValueError("unbalanced tree")
        s = n//h
        for q,k,b in zip(qs,ranks,blocks):
            if not 1<=k<=s or q.shape!=(h,s,s) or b.shape!=(h,s-k,s-k):
                raise ValueError("invalid level dimensions")
            h,s = h//2,2*k
        if blocks[-1].shape!=(1,s,s):
            raise ValueError("invalid root")
        return cls(SharedBasis(order,qs,ranks),blocks)

    def power(self,exponent):
        """Integer matrix power in the reduced coordinates."""
        n = index(exponent)
        if n<0:
            return self.inverse().power(-n)
        return Reduced(self.basis,tuple(torch.linalg.matrix_power(b,n) if b.size(1) else b
                                        for b in self.blocks))


@dataclass(frozen=True)
class Reduction:
    operators: tuple
    relative_errors: tuple
    level_ranks: tuple
    saturated: tuple

    @property
    def nbytes(self):
        return self.operators[0].basis.nbytes+sum(x.coefficient_bytes for x in self.operators)


def _energy(a):
    return a.double().square().sum().item()


def _outer_energy(u,v):
    """Squared Frobenius norm of all u[j] v[j^1]^T."""
    u,v = u.double(),v.double()
    return ((u.mT@u)*_swap(v.mT@v)).sum().item()


def _gram(edges,m,s):
    """All crossing factors on each side, restricted to current coordinates."""
    gram = torch.zeros(m,s,s,dtype=torch.double)
    for family in edges:
        for u,v in family.values():
            for f in ((u,) if u is v else (u,v)):
                t = f.reshape(m,s,-1).double()
                gram.baddbmm_(t,t.mT)
    if not torch.isfinite(gram).all():
        raise ValueError("nonfinite or overflowing factors")
    return gram


def _directions(blocks,gram,cap,tol,closure):
    # A common invariant subspace must cover every unresolved interaction
    # and be invariant under every diagonal block and its transpose.
    m,s,_ = gram.shape
    limit = min(s,cap)
    eig,q = torch.linalg.eigh(gram)
    eig,q = eig.flip(1),q.flip(2)
    cutoff = max(tol**2,64*s*torch.finfo(gram.dtype).eps)
    requested = max(1,int((eig>cutoff*eig[:,:1].clamp_min(0)).sum(1).max()))
    k = min(limit,requested)
    saturated = requested>limit
    if closure:
        while k<s:
            v = q[:,:,:k]
            rem = q[:,:,k:]
            extra = gram.new_zeros(m,s-k,s-k)
            for b in blocks:
                d = b.double()
                scale = d.norm(dim=(1,2),keepdim=True).clamp_min(1e-150)
                for mat in (d,d.mT):
                    t = (rem.mT @ (mat @ v))/scale
                    extra.baddbmm_(t,t.mT)
            eig,z = torch.linalg.eigh(extra)
            count = int((eig>tol**2).sum(1).max())
            if not count:
                break
            saturated |= count+k>limit
            if k==limit:
                break
            q = torch.cat((v,rem @ z.flip(2)),dim=2)
            k = min(limit,k+count)
    return q,k,saturated


def _lift(edges,h,q,k,coarse):
    """Rotate remaining factors, measure discarded rectangles, merge siblings."""
    lost = 0.
    for j,(u,v) in list(edges.items()):
        def rotate(f):
            return (q.mT @ f.double().reshape(h,q.size(1),-1))
        a = rotate(u)
        b = a if u is v else rotate(v)
        def join(t):
            return t.reshape(j,-1,t.size(-1))
        # Lost detail rows times every opposite column, plus lost detail
        # columns on retained rows. The two sets are disjoint.
        if k<q.size(1):
            lost += _outer_energy(join(a[:,k:]),v)
            lost += _outer_energy(join(a[:,:k]),join(b[:,k:]))
        left = join(a[:,:k]).contiguous()
        right = left if a is b else join(b[:,:k]).contiguous()
        edges[j] = left,right
    parent = coarse.new_zeros(h//2,2*k,2*k)
    parent[:,:k,:k] = coarse[::2]
    parent[:,k:,k:] = coarse[1::2]
    if h in edges:
        u,v = edges.pop(h)
        cross = u @ _swap(v).mT
        parent[:,:k,k:] = cross[::2]
        parent[:,k:,:k] = cross[1::2]
    return parent,max(lost,0.)


@torch.no_grad()
def reduce_family(models,*,max_rank=4,rtol=1e-6,max_error=1e-5,closure=True):
    """Discover a shared nested basis from wittalgebra-compatible operators.

    max_rank caps the directions passed from each node to its parent.
    A failed fit raises unless explicitly using max_error=None to inspect
    the approximation. The error report concerns individual input matrices
    in Frobenius norm, before rounding the representation to storage dtype.
    """
    models = [m.tree() if isinstance(m,Uniform) else m for m in models]
    cap = index(max_rank)
    if (not models or cap<1 or not 0<rtol<1 or
            (max_error is not None and (not math.isfinite(max_error) or max_error<0))):
        raise ValueError("provide operators, positive rank, and valid tolerances")
    first = snapshot(models[0])
    dtype = first.leaves.dtype
    g,b,_ = first.leaves.shape
    ops = [first]
    for model in models[1:]:
        tree = snapshot(model)
        if tree.leaves.shape!=first.leaves.shape or tree.leaves.dtype!=dtype:
            raise ValueError("expected identical partition dimensions and precision")
        ops.append(_align(first,tree))
    if any(not torch.isfinite(a.leaves).all() for a in ops):
        raise ValueError("nonfinite input")
    edges = [dict(a.edges) for a in ops]
    blocks = [a.leaves.double() for a in ops]
    discarded = [0.]*len(ops)
    parts = [[] for _ in ops]
    ranks,transforms,saturated = [],[],[]
    h = g
    while h>=2:
        gram = _gram(edges,h,blocks[0].size(1))
        q,k,full = _directions(blocks,gram,cap,rtol,closure)
        if full:
            saturated.append(h)
        transforms.append(q.to(dtype))
        ranks.append(k)
        for i,block in enumerate(blocks):
            z = q.mT @ block @ q
            discarded[i] += _energy(z[:,:k,k:])+_energy(z[:,k:,:k])
            parts[i].append(z[:,k:,k:].clone(memory_format=torch.contiguous_format))
            blocks[i],loss = _lift(edges[i],h,q,k,z[:,:k,:k])
            discarded[i] += loss
        h //= 2
    basis = SharedBasis(first.order,tuple(transforms),tuple(ranks))
    output,errors = [],[]
    for i,rows in enumerate(parts):
        rows.append(blocks[i])
        total = sum(map(_energy,rows))+discarded[i]
        if not math.isfinite(total):
            raise ValueError("nonfinite or overflowing reduction")
        errors.append(math.sqrt(discarded[i]/total) if total else 0.)
        output.append(Reduced(basis,tuple(t.to(dtype) for t in rows)))
    if max_error is not None and max(errors)>max_error:
        raise ValueError(f"shared reduction lost {max(errors):.4g} relative Frobenius norm")
    return Reduction(tuple(output),tuple(errors),tuple(ranks),tuple(saturated))
