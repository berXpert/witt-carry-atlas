"""Balanced rank-one sibling discovery using a vectorized entry oracle.

The callback receives two broadcastable NumPy integer arrays and returns
A[rows, cols] in their broadcast shape. Use discover_axes for independent permutations. See SKETCH.md for the identifiability conditions.
"""
from operator import index

import numpy as np
import torch
from torch import nn
from witttree import TreeProjection, levels


def _shape(width, leaf):
    width, leaf = index(width), index(leaf)
    if leaf < 2 or width < 2*leaf or width % leaf:
        raise ValueError("expected a leaf size >=2 and at least two whole leaves")
    return width, leaf, levels(width//leaf)


def _get(entries, i, j):
    a = np.asarray(entries(i, j))
    if a.shape != np.broadcast_shapes(i.shape, j.shape) or a.dtype.kind not in "fiu":
        raise ValueError("expected real entries in broadcast shape")
    a = a.astype(np.float64, copy=False)
    if not np.isfinite(a).all():
        raise ValueError("nonfinite matrix entries")
    return a


def _cluster(w, a, b, rtol):
    # If at least half the ratios coincide, a middle order statistic
    # hits that cluster. Test both central positions and keep the larger.
    x, y = w[:, a], w[:, b]
    half = x.shape[1]//2
    with np.errstate(divide="ignore", invalid="ignore", over="ignore"):
        ratio = x/y
    pivots = np.partition(ratio, [half-1, half], axis=1)[:, half-1:half+1]
    both_zero = (x == 0) & (y == 0)
    def matches(center):
        with np.errstate(invalid="ignore"):
            close = np.abs(ratio-center) <= rtol*np.abs(center)
        return (close & np.isfinite(center) & (center != 0)) | both_zero
    u = matches(pivots[:, :1])
    v = matches(pivots[:, 1:])
    return np.where((u.sum(1) >= v.sum(1))[:, None], u, v)


def _split(entries, nodes, rtol, *, allow_stop=False):
    # Three distinct pivots guarantee a pair on the same side. Incoming
    # and outgoing rectangles have independent factors but the same support.
    pivots = nodes[:, :3, None]
    labels = nodes[:, None, :]
    rows = _get(entries, pivots, labels)
    cols = _get(entries, labels, pivots)
    m, size = nodes.shape
    done = np.zeros(m, dtype=bool)
    side = np.zeros_like(nodes, dtype=bool)
    for a, b in ((0,1), (0,2), (1,2)):
        pending = np.flatnonzero(~done)
        if not len(pending):
            break
        take = slice(None) if len(pending) == m else pending
        other = _cluster(rows[take], a, b, rtol) & _cluster(cols[take], a, b, rtol)
        valid = (other.sum(1) == size//2) & ~other[:, a] & ~other[:, b]
        side[pending[valid]] = other[valid]
        done[pending[valid]] = True
    if allow_stop and not done.any():
        return None
    if not done.all():
        raise ValueError(f"no identifiable rank-one split in {int((~done).sum())} "
                         f"node(s) of size {size}")
    result = np.empty_like(nodes)
    result[:, :size//2] = nodes[~side].reshape(m, -1)
    result[:, size//2:] = nodes[side].reshape(m, -1)
    return result


def discover_order(entries, width, leaf=8, *, rtol=1e-6):
    """Return external labels in inferred tree order, with arbitrary child flips.

    Probes three pivot rows and columns per node. Requires a balanced
    square hierarchy with generic nonzero rank-one sibling interactions.
    Incompatible splits can raise ValueError. A successful split is not a
    certificate of low rank. Verify on held-out values before deployment.
    """
    n, leaf, hs = _shape(width, leaf)
    if not 0 < rtol < 1:
        raise ValueError("rtol must be between zero and one")
    order = np.arange(n, dtype=np.int64)
    for h in hs:
        nodes = order.reshape(h//2, -1)
        nodes[:] = _split(entries, nodes, rtol)
    return order


def discover_partition(entries, width, *, rtol=1e-6):
    """Infer both an order and a common leaf size, with no depth supplied.

    Stop at the first level where every node rejects a rank-one split.
    A missing initial split or inconsistent depth raises ValueError.
    """
    n = index(width)
    if n < 4 or n%2 or not 0 < rtol < 1:
        raise ValueError("expected an even width >=4 and rtol between zero and one")
    order = np.arange(n, dtype=np.int64)
    block = n
    while block >= 4 and block%2 == 0:
        nodes = order.reshape(-1, block)
        children = _split(entries, nodes, rtol, allow_stop=block<n)
        if children is None:
            break
        nodes[:] = children
        block //= 2
    return order, block



def _axis_mask(samples,rtol):
    # Three among five pivots share a half. Intersect two ratio clusters
    # with the same anchor, since the two axes no longer share labels.
    count, k, size = samples.shape
    mask = np.zeros((count,size),dtype=bool)
    anchor = np.full(count,-1,dtype=np.int64)
    for a in range(3):
        pending = np.flatnonzero(anchor<0)
        if not len(pending):
            break
        part = samples if len(pending)==count else samples[pending]
        previous = np.zeros((len(pending),size),dtype=bool)
        for b in range(a+1,k):
            hit = _cluster(part,a,b,rtol)
            candidate = hit if k==4 else hit & previous
            ok = (candidate.sum(1)==size//2) & (anchor[pending]<0)
            mask[pending[ok]] = candidate[ok]
            anchor[pending[ok]] = a
            if (anchor[pending]>=0).all():
                break
            previous[hit.sum(1)>=size//2] = hit[hit.sum(1)>=size//2]
    return mask,anchor


def discover_axes(entries, width, *, rtol=1e-6):
    """Infer independent row and column orders and a common leaf size.

    Probe five pivot rows and columns per node (four at size four).
    Use fit_entries(..., order=rows, columns=cols, leaf=leaf) to fit.
    """
    n = index(width)
    if n < 4 or n%2 or not 0 < rtol < 1:
        raise ValueError("expected an even width >=4 and rtol between zero and one")
    row_order = np.arange(n,dtype=np.int64)
    col_order = row_order.copy()
    b = n
    while b>=4 and b%2==0:
        rows,cols = row_order.reshape(-1,b),col_order.reshape(-1,b)
        col_side,ri = _axis_mask(_get(entries,rows[:,:5,None],cols[:,None,:]),rtol)
        row_side,ci = _axis_mask(_get(entries,rows[:,None,:],cols[:,:5,None]),rtol)
        if b<n and (ri<0).all() and (ci<0).all():
            break
        if (ri<0).any() or (ci<0).any():
            raise ValueError(f"no consistent two-axis rank-one split at size {b}")
        # col_side is the sibling of ri. Orient the row labels accordingly,
        # then confirm that the second witness agrees about the pairing.
        idx = np.arange(len(rows))
        if not np.array_equal(row_side[idx,ri],col_side[idx,ci]):
            raise ValueError("inconsistent row and column witnesses")
        row_side ^= row_side[idx,ri,None]
        for nodes,other in ((rows,row_side),(cols,col_side)):
            children = np.stack((nodes[~other].reshape(len(nodes),-1),
                                 nodes[other].reshape(len(nodes),-1)),axis=1)
            nodes[:] = children.reshape(nodes.shape)
        b //= 2
    return row_order,col_order,b


class OrderedTree(nn.Module):
    """Gather inputs into a fitted tree and scatter outputs to original labels."""
    def __init__(self, projection, order, columns=None):
        super().__init__()
        if (not isinstance(projection, TreeProjection) or projection.i != projection.o
                or projection.parts != 1):
            raise ValueError("requires a square single-part TreeProjection")
        order = _permutation(order, projection.i)
        self.projection = projection
        self.register_buffer("order", torch.tensor(order, device=projection.blocks.device))

        columns = (None if columns is None else
                   torch.tensor(_permutation(columns,projection.i),device=projection.blocks.device))
        self.register_buffer("columns",columns)

    def forward(self, x):
        if not x.ndim or x.shape[-1] != self.order.numel():
            raise ValueError("incorrect input width")
        y = self.projection(x.index_select(-1, self.order if self.columns is None else self.columns))
        return y.new_empty(y.shape).index_copy_(-1, self.order, y)


def _permutation(order, width):
    p = np.asarray(order)
    if (p.dtype.kind not in "iu" or p.shape != (width,) or p.min() < 0
            or p.max() >= width or not np.bincount(p.astype(np.int64), minlength=width).all()):
        raise ValueError("expected a permutation of the external channel indices")
    return np.ascontiguousarray(p, dtype=np.int64)


@torch.no_grad()
def fit_entries(entries, width, leaf=8, *, order=None, columns=None, rtol=1e-6, dtype=torch.float32):
    """Discover an order and fit trainable rank-one sibling factors on CPU.

    Set leaf=None to also infer the common leaf size. Supplying a fixed
    order and leaf skips discovery. For each directed rectangle we
    query its first row and its column of greatest first-row magnitude.
    """
    if columns is not None and order is None:
        raise ValueError("a separate column order also requires a row order")
    if leaf is None:
        if order is not None:
            raise ValueError("specify a leaf size with a given order")
        order, leaf = discover_partition(entries, width, rtol=rtol)
    n, leaf, hs = _shape(width, leaf)
    if dtype not in (torch.float32, torch.float64):
        raise ValueError("expected float32 or float64")
    if order is None:
        order = discover_order(entries, n, leaf, rtol=rtol)
    order = _permutation(order, n)
    inputs = order if columns is None else _permutation(columns,n)
    with torch.random.fork_rng(devices=[]):
        p = TreeProjection(n, n, n//leaf, {h:1 for h in hs}).to(dtype=dtype)
    ids = order.reshape(-1, leaf)
    diagonal = _get(entries, ids[:, :, None], inputs.reshape(-1,1,leaf))
    p.blocks[:, 0].copy_(torch.from_numpy(diagonal))
    del diagonal
    for h in hs:
        target = order.reshape(h, -1)
        source = inputs.reshape(h//2, 2, -1)[:, ::-1].reshape(h, -1)
        row = _get(entries, target[:, :1], source)
        k = np.argmax(np.abs(row), axis=1)[:, None]
        pivot = np.take_along_axis(row, k, axis=1)
        if (pivot == 0).any():
            raise ValueError("zero pivot row, cross fit is unidentified")
        col = _get(entries, target, np.take_along_axis(source, k, axis=1))
        edge = p.edges[str(h)]
        edge.up.view(h, -1).copy_(torch.from_numpy(col))
        down = (row/pivot).reshape(h//2, 2, -1)[:, ::-1].copy()
        edge.down.copy_(torch.from_numpy(down).reshape_as(edge.down))
    return OrderedTree(p, order, columns)
