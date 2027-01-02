"""Common reducing subspaces for small dense families and shared projection inputs."""
from math import isfinite
from operator import index

import torch
from torch import nn


def _family(weights):
    if isinstance(weights,torch.Tensor):
        a = weights
    else:
        rows = tuple(weights)
        if not rows or any(not isinstance(t,torch.Tensor) or t.shape!=rows[0].shape for t in rows):
            raise ValueError("expected a nonempty family with matching shapes")
        a = torch.stack(rows)
    if (a.ndim!=3 or min(a.shape)<1 or a.device.type!="cpu" or
            a.dtype not in (torch.float32,torch.float64) or not torch.isfinite(a).all()):
        raise ValueError("expected finite CPU weights [maps, output, input]")
    return a.detach()


def _size(m):
    return sum(t.numel()*t.element_size() for t in m.state_dict().values())


def _rotated(a,q,g):
    b = q.T@a@q
    n = b.size(-1)//g
    diag = b.reshape(-1,g,n,g,n).diagonal(dim1=1,dim2=3).movedim(-1,1)
    return b,diag


def _seed(a,steps,seed):
    # Smooth a traceless symmetric test matrix with the commutator
    # normal operator. Identity is a trivial zero mode and is projected out.
    n = a.size(-1)
    rng = torch.Generator().manual_seed(seed)
    x = torch.randn(n,n,dtype=a.dtype,generator=rng)
    x = (x+x.T)/2
    c = (a.mT@a+a@a.mT).sum(0)
    bound = 2*float(torch.linalg.eigvalsh(c)[-1])
    if not bound:
        return torch.eye(n,dtype=a.dtype)
    for _ in range(steps):
        t = c@x - (a.mT@(x@a)+a@(x@a.mT)).sum(0)
        x -= (t+t.T)*(.5/bound)
        x.diagonal().sub_(x.trace()/n)
        x /= x.norm().clamp_min(1e-30)
    return torch.linalg.eigh(x)[1]


def _refine(a,q,g,iterations):
    # Ascend the diagonal-block energy on the orthogonal group.
    n = q.size(0)
    eye = torch.eye(n,dtype=q.dtype)
    step = 1.
    b,d = _rotated(a,q,g)
    score = float(d.square().sum())
    for _ in range(iterations):
        z = torch.zeros_like(b)
        z.reshape(-1,g,n//g,g,n//g).diagonal(dim1=1,dim2=3).copy_(d.movedim(1,-1))
        u = (b.mT@z-z@b.mT).sum(0)
        u = (u-u.T)/2
        norm = float(u.norm())
        if norm<1e-13:
            break
        step = min(2.,step*1.5)
        for _ in range(20):
            t = (.5*step/norm)*u
            trial = q@torch.linalg.solve(eye-t,eye+t)
            nb,nd = _rotated(a,trial,g)
            new = float(nd.square().sum())
            if new>score:
                q,b,d,score = trial,nb,nd,new
                break
            step *= .5
        else:
            break
    return q


class InvariantFamily(nn.Module):
    """One orthogonal basis, equal-sized diagonal blocks for each operator."""
    def __init__(self,basis,blocks):
        super().__init__()
        self.register_buffer("basis",basis)
        self.register_buffer("blocks",blocks)

    @property
    def nbytes(self):
        return _size(self)

    def forward(self,x,which=None):
        """Apply all maps to [...,n] yielding [...,maps,n], or just map which."""
        m,g,s,_ = self.blocks.shape
        xq = (x@self.basis).reshape(-1,g,s).transpose(0,1)
        if which is None:
            z = (xq@self.blocks.mT).permute(2,0,1,3).reshape(*x.shape[:-1],m,g*s)
        else:
            z = (xq@self.blocks[index(which)].mT).transpose(0,1).reshape_as(x)
        return z@self.basis.T

    def dense(self):
        q = self.basis.reshape(len(self.basis),len(self.blocks[0]),-1).transpose(0,1)
        z = (self.blocks@q.mT).flatten(1,2)
        return self.basis@z

    def chain(self,indices):
        """Compile the written product of fitted maps. The rightmost acts first."""
        ids = tuple(map(index,indices))
        if not ids:
            raise ValueError("empty sequence")
        c = self.blocks[ids[0]].clone()
        for j in ids[1:]:
            c = c@self.blocks[j]
        return InvariantFamily(self.basis,c.unsqueeze(0))


@torch.no_grad()
def fit_invariants(weights,groups,*,filter_steps=96,iterations=32,seed=35,max_error=1e-5):
    """Fit A_i ~= Q diag(B_ij) Q.T. Return the family and per-map relative errors.

    groups is a specified count of equal-dimensional subspaces. Input is a
    real CPU tensor [m,n,n] or iterable of square matrices. This is a dense,
    nonconvex fit. Error is evaluated after casting back to storage precision.
    Set max_error=None to inspect a failed fit. Validate products separately.
    """
    a = _family(weights)
    g,steps,it = map(index,(groups,filter_steps,iterations))
    if (a.shape[1]!=a.shape[2] or g<1 or a.shape[1]%g or steps<0 or it<0 or
            (max_error is not None and (not isfinite(max_error) or max_error<0))):
        raise ValueError("invalid square dimensions, equal group count or fit controls")
    raw = a.double()
    scale = raw.abs().amax()
    unit = raw/scale if scale else raw
    q = torch.eye(a.size(1),dtype=torch.double)
    if g>1 and scale:
        if steps:
            q = _seed(unit,steps,index(seed))
        q = _refine(unit,q,g,it)
    blocks = _rotated(raw,q,g)[1].to(a.dtype).clone(memory_format=torch.contiguous_format)
    model = InvariantFamily(q.to(a.dtype),blocks)
    error = (model.dense().double()-raw).norm(dim=(1,2))/raw.norm(dim=(1,2)).clamp_min(1e-300)
    if not torch.isfinite(error).all() or max_error is not None and error.max()>max_error:
        raise ValueError(f"relative Frobenius error {float(error.max()):.6g} exceeds tolerance")
    return model,tuple(error.tolist())


class SharedInputs(nn.Module):
    """Trainable low-rank bank sharing one input projection across outputs."""
    def __init__(self,up,down):
        super().__init__()
        self.up = nn.Parameter(up)
        self.down = nn.Parameter(down)

    @property
    def nbytes(self):
        return _size(self)

    def forward(self,x,which=None):
        """Apply all maps to [...,d] yielding [...,maps,out], or one output."""
        z = x@self.down.T
        if which is not None:
            return z@self.up[index(which)].T
        return (z@self.up.flatten(0,1).T).unflatten(-1,self.up.shape[:2])

    def dense(self):
        return self.up@self.down


@torch.no_grad()
def fit_shared_inputs(weights,rank,*,inputs=None,ridge=1e-6):
    """Fit a joint right subspace, optionally weighted by uncentered activations.

    Real CPU [maps,out,in] matrices. Each input token is one row of inputs
    with trailing dimension in. No bias is introduced. The adaptive ridge
    multiplies mean squared input magnitude. Stored factors have equal
    corresponding column and row norms, ready for a fresh optimizer.
    """
    a = _family(weights)
    m,o,n = a.shape
    r = index(rank)
    if not 1<=r<=min(m*o,n) or not isfinite(ridge) or ridge<=0:
        raise ValueError("invalid rank or ridge")
    w = a.double().flatten(0,1)
    if inputs is not None:
        if (inputs.device.type!="cpu" or not inputs.ndim or inputs.shape[-1]!=n or
                not inputs.numel() or not inputs.is_floating_point() or not torch.isfinite(inputs).all()):
            raise ValueError("expected finite input rows of matching width")
        x = inputs.reshape(-1,n).double()
        c = x.T@x/len(x)
        if not torch.isfinite(c).all() or not c.trace():
            raise ValueError("invalid calibration energy")
        c.diagonal().add_(ridge*c.trace()/n)
        chol = torch.linalg.cholesky(c)
        w = w@chol
    u,s,v = torch.linalg.svd(w,full_matrices=False)
    left,right = u[:,:r]*s[:r],v[:r]
    if inputs is not None:
        right = torch.linalg.solve_triangular(chol,right,upper=False,left=False)
    scale = (left.norm(dim=0)/right.norm(dim=1)).sqrt()
    scale = torch.where(scale>0,scale,1.)
    up = (left/scale).reshape(m,o,r).to(a.dtype).contiguous()
    down = (right*scale[:,None]).to(a.dtype).contiguous()
    if not torch.isfinite(up).all() or not torch.isfinite(down).all():
        raise ValueError("nonfinite fitted coordinates")
    return SharedInputs(up,down)
