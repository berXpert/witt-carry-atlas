"""Matched calibration control for the earlier global low-rank correction."""
import torch
import numpy as np
from witttree import TreeProjection
from wittrank import fit
from .activation import _covariance


@torch.no_grad()
def fit_flat_active(weight,groups,budget,covariance,*,parts=1,ridge=.01,sweeps=4):
    """Alternate exact block and global updates under the same ridge loss."""
    if not isinstance(sweeps,int) or sweeps<0 or weight.ndim!=2:
        raise ValueError("invalid sweep count or matrix")
    m,n = weight.shape
    g,r,p = groups,budget,parts
    if p<1 or m%p or not weight.is_floating_point():
        raise ValueError("invalid parts or dtype")
    with torch.random.fork_rng(devices=[]):
        layer = TreeProjection(n,m//p,g,{1:r},parts=p).double()
    c = _covariance(covariance,n,ridge)
    if c is None:
        c = np.eye(n)
    rows = m//g
    width = n//g
    # Group all parts of each output leaf together in the previous fitter's order.
    w = weight.detach().cpu().double().numpy()
    w = w.reshape(p,g,-1,n).transpose(1,0,2,3).reshape(m,n)
    source = fit(w,g,r)
    u,v = source.up,source.down
    l = np.linalg.cholesky(c)
    inv = np.linalg.inv(l)
    blocks = np.zeros_like(w)
    def solve_blocks(rest):
        for j in range(g):
            sl = slice(j*width,(j+1)*width)
            row = slice(j*rows,(j+1)*rows)
            blocks[row,sl] = np.linalg.solve(c[sl,sl],c[sl]@rest[row].T).T
    solve_blocks(w-u@v)
    if r:
        for _ in range(sweeps):
            left,s,right = np.linalg.svd((w-blocks)@l,full_matrices=False)
            root = s[:r]**.5
            u,v = left[:,:r]*root,(root[:,None]*right[:r])@inv
            solve_blocks(w-u@v)
        # Balance the factors in the original coordinates as in fit_active.
        left,s,right = np.linalg.svd(u@v,full_matrices=False)
        root = s[:r]**.5
        u,v = left[:,:r]*root,root[:,None]*right[:r]
        # The QKV rows in a global factor are part-major, not leaf-major.
        native = u.reshape(g,p,rows//p,r).transpose(1,0,2,3)
        layer.edges["1"].up.copy_(torch.tensor(native).reshape_as(layer.edges["1"].up))
        layer.edges["1"].down[0].copy_(torch.tensor(v))
    idx = np.arange(g)
    b = blocks.reshape(g,rows,g,width)[idx,:,idx,:]
    layer.blocks.copy_(torch.tensor(b).reshape_as(layer.blocks))
    expected = (blocks+u@v).reshape(g,p,rows//p,n).transpose(1,0,2,3).reshape(m,n)
    torch.testing.assert_close(layer.matrix().double(),torch.tensor(expected),atol=1e-10,rtol=1e-8)
    return layer.to(weight)
