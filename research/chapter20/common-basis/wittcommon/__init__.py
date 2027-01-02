"""Common bases for whole families of implicit products."""
from importlib.util import find_spec

from . import cycles, local, orthogonal

__version__ = "0.1.0"
__all__ = ["discover", "local", "orthogonal", "cycles"]


def discover(matrices, *, method="auto", tol=1e-10, seed=35):
    """Return the first verified fit, or None on an inconclusive search.

    Auto tries small repeated rotations, optionally shared Fourier cycles
    when wittbasis 0.1.0 is installed, then a general orthogonal splitting.
    The last fit takes cubic time. Select a method to limit the search.
    Cycle symmetries require exact equality regardless of numerical tol.
    """
    if method not in ("auto","local","cycles","orthogonal"):
        raise ValueError("unknown discovery method")
    if not 0 <= tol < 1:
        raise ValueError("tol must be in [0,1)")
    items = tuple(matrices)
    if method in ("auto","local"):
        p = local.discover(items,tol=tol,seed=seed)
        if method == "local" or p is not None:
            return p
    if method == "cycles" or (method == "auto" and find_spec("wittbasis") is not None):
        p = cycles.discover(items)
        if method == "cycles" or p is not None:
            return p
    return orthogonal.discover(items,tol=tol,seed=seed)
