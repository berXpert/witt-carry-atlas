"""Two-sided proposal for hidden increasing hierarchical similarities."""
from operator import index

from .tree import MAX_ROWS, _recover


def fit_cross(n, get):
    """Recover a shared hierarchy for two different orderings or populations.

    Assume every occupied leaf is present on both sides and that levels
    strictly increase to a shared maximum leaf score. A pivot row identifies
    a matching column by that maximum. Their buckets of common scores now
    represent the same subtrees even when bucket sizes differ. Recurse on
    each pair of buckets. Work is capped at O(n log n) entry probes.

    The coverage assumption may fail silently on partial observations.
    The caller must validate unseen entries. Oracle exceptions propagate.
    """
    n = index(n)
    if n < 1 or n > MAX_ROWS:
        return None
    return _recover(n, get)
