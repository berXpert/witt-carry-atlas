"""Fit witttree projections to the second moment of the actual layer inputs."""
from operator import index

import numpy as np
import torch
from witttree import TreeSVD


def _covariance(covariance,n,ridge):
    if not isinstance(covariance,torch.Tensor) or not covariance.is_floating_point():
        raise ValueError("expected a real torch second moment")
    c = covariance.detach().to(device="cpu",dtype=torch.float64).numpy()
    if c.shape!=(n,n) or not np.isfinite(c).all():
        raise ValueError("expected a finite input-width square second moment")
    if not np.isfinite(ridge) or ridge<=0:
        raise ValueError("ridge must be positive")
    scale = np.abs(c).max()
    if scale==0:
        return None
    c = c/scale
    if np.abs(c-c.T).max()>1e-5:
        raise ValueError("second moment must be symmetric")
    c = (c+c.T)*.5
    eig = np.linalg.eigvalsh(c)
    if eig[0] < -1e-5*eig[-1]:
        raise ValueError("second moment must be positive semidefinite")
    c += (ridge*c.trace()/n + max(0.,-eig[0]))*np.eye(n)
    return c


def _rank(x,r):
    u,s,v = np.linalg.svd(x,full_matrices=False)
    return (u[:,:r]*s[:r])@v[:r]


@torch.no_grad()
def fit_active(weight,groups,budget,covariance,*,parts=1,ridge=.01,sweeps=4):
    """Reduce mean squared output error for a fixed dyadic partition.

    Supply the uncentered moment X.T @ X / len(X) in the SAME input order
    as weight. All parts share this input distribution. The loss adds
    ridge times mean activation energy per coordinate as a weight penalty.
    A scalar budget charges the same ranks as TreeSVD. Offline CPU float64
    fitting returns trainable factors on the source device and dtype.
    """
    sweeps = index(sweeps)
    if sweeps<0:
        raise ValueError("sweeps must be nonnegative")
    if not isinstance(weight,torch.Tensor) or not weight.is_floating_point():
        raise ValueError("expected a real weight matrix")
    w = weight.detach().to(device="cpu",dtype=torch.float64)
    plan = TreeSVD(w,groups,parts=parts)
    ranks = plan.ranks(budget)
    g,p,n,o = plan.g,plan.parts,plan.i,plan.o
    c = _covariance(covariance,n,ridge)
    baseline = plan.project(ranks)
    if c is None:
        return baseline.to(weight)
    # Tilewise whitening only mixes channels within a leaf. Hence the
    # transformed sibling ranks correspond to legal ranks after inversion.
    b = n//g
    chol = np.stack([np.linalg.cholesky(c[j:j+b,j:j+b]) for j in range(0,n,b)])
    def transform(a,maps):
        return (a.reshape(-1,g,b).transpose(1,0,2)@maps).transpose(1,0,2).reshape(-1,n)

    x = w.numpy()
    scaled = TreeSVD(torch.from_numpy(transform(x,chol)),g,parts=p).project(budget)
    a = transform(scaled.matrix().numpy(),np.linalg.inv(chol))
    plain = baseline.matrix().numpy()
    def loss(y):
        delta = x-y
        return np.sum((delta@c)*delta)
    if loss(plain)<loss(a):
        a = plain
    else:
        ranks = scaled.ranks
    if sweeps:
        # Eliminate all other inputs as a fixed offset. Each rectangle is
        # then an ordinary regression, optionally constrained in rank.
        residual = (x-a).reshape(p,o,n)
        full = x.reshape(p,o,n)
        jobs = []
        for h,r in [(g,None),*sorted(ranks.items(),reverse=True)]:
            for j in range(h):
                source = j if r is None else j^1
                rows = slice(j*(o//h),(j+1)*(o//h))
                cols = slice(source*(n//h),(source+1)*(n//h))
                inv = np.linalg.inv(np.linalg.cholesky(c[cols,cols]))
                jobs.append((rows,cols,r,inv))
        def update(job):
            rows,cols,r,inv = job
            delta = residual[:,rows,:].reshape(-1,n).copy()
            delta[:,cols] = full[:,rows,cols].reshape(-1,inv.shape[0])
            target = (delta@c[:,cols])@inv.T
            value = (_rank(target,r) if r is not None else target)@inv
            residual[:,rows,cols] = full[:,rows,cols]-value.reshape(p,-1,inv.shape[0])
        for _ in range(sweeps):
            for job in jobs:
                update(job)
            if not ranks:
                break
        if ranks:
            for job in jobs[:g]:
                update(job)
        a = x-residual.reshape(-1,n)
    if loss(a)>loss(plain):
        return baseline.to(weight)
    # Re-factor in unwhitened coordinates for balanced trainable factors.
    return TreeSVD(torch.from_numpy(a),g,parts=p).project(ranks).to(weight)
