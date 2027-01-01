"""Optimal sibling-rank scheduling for a fixed dyadic weight layout.

The uncompressed pieces are leaf blocks. Every other entry belongs to
exactly one directed sibling rectangle. All rectangles at a given level
receive the same rank. See FIT.md for the optimization argument.
"""
from operator import index

import numpy as np
import torch


def _count(value, label):
    if isinstance(value, bool):
        raise ValueError(f"{label} must be an integer")
    try:
        return index(value)
    except TypeError as exc:
        raise ValueError(f"{label} must be an integer") from exc


class TreeSVD:
    """Offline, CPU float64 decomposition reusable across budgets.

    The weight is a real torch.Tensor [parts*out_features, in_features]
    with rows ordered first by part, then by channel. Paired children
    exchange data via independent directed low-rank maps. No fitted edge
    crosses more than one level. The dense SVD work arrays live on this
    fitter only. Keeping just project(budget) discards those work arrays.
    """

    def __init__(self, weight, groups, *, parts=1):
        g, p = _count(groups, "groups"), _count(parts, "parts")
        if g < 2 or g & (g-1) or p < 1:
            raise ValueError("expected a power-of-two leaf count >= 2 and positive parts")
        if not isinstance(weight, torch.Tensor) or weight.ndim != 2 or not weight.is_floating_point():
            raise ValueError("expected a real floating-point matrix")
        m,n = weight.shape
        if not m or not n or m % (p*g) or n % g:
            raise ValueError("input and per-part output sizes must divide into whole leaves")
        self.i, self.o, self.g, self.parts = n, m//p, g, p
        self.dtype, self.device = weight.dtype, weight.device
        w = weight.detach().to(device="cpu",dtype=torch.float64).numpy()
        if not np.isfinite(w).all():
            raise ValueError("nonfinite weight")
        self.scale = float(np.abs(w).max()) or 1.
        x = w/self.scale
        self._norm = np.linalg.norm(x)
        self._spectra = {}

        def tiles(h, flip):
            # Output rows of one child include every part (e.g. Q/K/V).
            ids = np.arange(h)
            a = x.reshape(p,h,self.o//h,h,n//h).transpose(1,3,0,2,4)
            return a[ids,ids ^ flip]

        self._leaves = tiles(g,0)*self.scale
        gains = []
        for level in range(1,g.bit_length()):
            h = 1 << level
            edges = tiles(h,1).reshape(h,m//h,n//h)
            u,s,vh = np.linalg.svd(edges, full_matrices=False)
            self._spectra[h] = u,s,vh
            # Marginal saved squared error of a rank increment at level h.
            # A stable sort puts earlier singular directions first on ties.
            gains.extend((h,float(value)) for value in (s*s).sum(axis=0))
        self._gains = tuple(sorted(gains,key=lambda item: -item[1]))
        self.capacity = len(gains)

    def ranks(self, budget):
        """Best per-level ranks, ties broken by coarser level first.

        One budget unit uses parts*out_features+in_features scalar
        parameters. Above full per-level rank further spending is useless.
        """
        budget = _count(budget, "budget")
        if budget < 0:
            raise ValueError("budget must be nonnegative")
        result = {}
        for h,_ in self._gains[:budget]:
            result[h] = result.get(h,0)+1
        return dict(sorted(result.items()))

    def relative_error(self,budget):
        """Minimum relative Frobenius error, before roundoff in factor storage."""
        ranks = self.ranks(budget)
        tail = sum(np.square(s[:,ranks.get(h,0):]).sum()
                   for h,(_,s,_) in self._spectra.items())
        return float(np.sqrt(tail)/self._norm) if self._norm else 0.

    def project(self,budget):
        """Fit with a scalar rank budget or an explicit {child count: rank} dict."""
        from .projection import TreeProjection
        if isinstance(budget,dict):
            ranks = {}
            for h,r in budget.items():
                h,r = _count(h,"child count"), _count(r,"rank")
                if h not in self._spectra or not 0 <= r <= self._spectra[h][1].shape[1]:
                    raise ValueError("invalid level or rank")
                if r:
                    ranks[h] = r
        else:
            ranks = self.ranks(budget)
        with torch.no_grad(), torch.random.fork_rng(devices=[]):
            module = TreeProjection(self.i,self.o,self.g,ranks,parts=self.parts,
                                    bias=False).to(device=self.device,dtype=self.dtype)
            module.blocks.copy_(torch.from_numpy(self._leaves))
            for h,r in ranks.items():
                u,s,vh = self._spectra[h]
                root = np.sqrt(s[:,:r]) * np.sqrt(self.scale)
                up = (u[:,:,:r]*root[:,None,:]).reshape(h,self.parts,self.o//h,r)
                # down is indexed by the sender, up by the recipient.
                down = (root[:,:,None]*vh[:,:r,:])[np.arange(h)^1]
                edge = module.edges[str(h)]
                edge.down.copy_(torch.from_numpy(down))
                edge.up.copy_(torch.from_numpy(up))
        return module


def fit_projection(weight, groups, budget, *, parts=1):
    """Return a trainable TreeProjection fitted to a dense weight, excluding bias.

    With an integer budget choose ranks minimizing Frobenius error for
    this layout. A dict requests explicit ranks. Fitting copies weights
    to CPU float64. The projection preserves input device and dtype.
    """
    return TreeSVD(weight,groups,parts=parts).project(budget)
