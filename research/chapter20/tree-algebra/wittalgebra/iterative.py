"""Solve against the original operator using an optional approximate inverse."""
from dataclasses import dataclass
from math import isfinite
from operator import index

import torch


@dataclass(frozen=True)
class IterativeResult:
    """Residual is recomputed against the supplied forward product on exit."""
    x: torch.Tensor
    converged: bool
    iterations: int
    products: int
    inverses: int
    relative_residual: float


def _checked(callback, x):
    y = callback(x)
    if (not isinstance(y, torch.Tensor) or y.shape != x.shape
            or y.dtype != x.dtype or y.device != x.device):
        raise ValueError("expected a product matching the input vector")
    if not torch.isfinite(y).all():
        raise ArithmeticError("nonfinite product")
    return y


def _start(apply, b, x0, rtol, atol, maxiter):
    if (not callable(apply) or not isinstance(b, torch.Tensor) or b.ndim != 1
            or not b.numel() or b.dtype not in (torch.float32, torch.float64)
            or not torch.isfinite(b).all()):
        raise ValueError("expected a linear product and one finite floating-point vector")
    if (not 0 <= rtol < 1 or not 0 <= atol < float("inf")
            or (rtol == 0 and atol == 0) or index(maxiter) < 0):
        raise ValueError("invalid tolerances or iteration limit")
    if x0 is None:
        x = torch.zeros_like(b)
        r = b.clone()
    else:
        if (not isinstance(x0, torch.Tensor) or x0.shape != b.shape or x0.dtype != b.dtype
                or x0.device != b.device or not torch.isfinite(x0).all()):
            raise ValueError("incompatible initial guess")
        x = x0.clone()
        r = b - _checked(apply, x)
    norm = float(b.norm())
    if not isfinite(norm):
        raise ArithmeticError("right-hand side norm overflow")
    return x, r, norm, max(rtol*norm, atol)


def _finish(x, r, norm, tol, iterations, products, inverses):
    residual = float(r.norm())
    if not isfinite(residual):
        raise ArithmeticError("nonfinite final residual")
    return IterativeResult(x, residual <= tol, iterations, products, inverses,
                           residual / norm if norm else residual)


@torch.no_grad()
def refine(apply, b, solve, *, x0=None, rtol=1e-9, atol=0., maxiter=8):
    """Iterate x <- x + solve(b - apply(x)) with a fixed approximate inverse.

    One vector at a time. Callbacks must leave their arguments intact.
    Requires a contractive error iteration for reliable convergence. Always
    inspect .converged before using the answer. For zero b the residual is
    absolute. This is an inference routine with no autograd graph.
    """
    if not callable(solve):
        raise ValueError("expected a solve function")
    x, r, norm, tol = _start(apply, b, x0, rtol, atol, maxiter)
    k = 0
    while k < maxiter and float(r.norm()) > tol:
        x.add_(_checked(solve, r))
        r = b - _checked(apply, x)
        k += 1
    return _finish(x, r, norm, tol, k, k + int(x0 is not None), k)


@torch.no_grad()
def pcg(apply, b, *, preconditioner=None, x0=None, rtol=1e-9, atol=0., maxiter=None):
    """Preconditioned conjugate gradients for a real SPD operator.

    Pass a fixed SPD approximate inverse such as factor.solve. Positivity
    checks on visited vectors alone cannot establish definiteness. One
    floating-point vector [n] per call, without autograd. Callbacks must
    leave their inputs intact. A stalled solve returns .converged=False.
    The stopping threshold is max(atol, rtol * norm(b)). For zero b the
    reported residual is absolute. Default iteration limit is n.
    """
    if preconditioner is not None and not callable(preconditioner):
        raise ValueError("expected a preconditioner function")
    if maxiter is None:
        maxiter = b.numel() if isinstance(b, torch.Tensor) else 0
    x, r, norm, tol = _start(apply, b, x0, rtol, atol, maxiter)
    k = inverses = 0
    products = int(x0 is not None)
    last = None
    if float(r.norm()) <= tol or not maxiter:
        return _finish(x, r, norm, tol, k, products, inverses)
    while k < maxiter:
        z = r
        if preconditioner is not None:
            z = _checked(preconditioner, r)
            inverses += 1
        rho = float(r.dot(z))
        if not isfinite(rho) or rho <= 0:
            raise ArithmeticError("preconditioner failed positive curvature check")
        p = z.clone() if last is None else p.mul_(rho/last).add_(z)
        q = _checked(apply, p)
        products += 1
        pq = float(p.dot(q))
        if not isfinite(pq) or pq <= 0:
            raise ArithmeticError("operator failed positive curvature check")
        alpha = rho/pq
        x.add_(p, alpha=alpha)
        r.add_(q, alpha=-alpha)
        k += 1
        last = rho
        if float(r.norm()) <= tol or k == maxiter:
            r = b - _checked(apply, x)
            products += 1
            if float(r.norm()) <= tol:
                break
            # Restart after a discrepancy in the recursively updated residual.
            last = None
    return _finish(x, r, norm, tol, k, products, inverses)
