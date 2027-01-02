"""Exact ranks, independent spectral checks and optional NumPy/SciPy timing."""
import sys

import numpy as np

from examples.chapter import action, partner, table
from wittbasis import discover, from_table, partner_rank, probe


def check(n):
    f = table(n)
    p = from_table(f)
    rank, losses = partner_rank(f, details=True)
    reads = probe(lambda i,j:f[i*j % n],n,seed=35)
    assert reads.plan.status == "sampled"
    np.testing.assert_array_equal(reads.plan.data,p.data)
    x = np.random.default_rng(58).standard_normal(n)
    z = action(n,x)
    err = np.linalg.norm(p @ x-z)/np.linalg.norm(z)
    assert err < 1e-11
    sig = p.singular_values()
    assert (sig > np.finfo(float).eps*n*sig[0]).sum() == rank
    m = len(p.layout.cycles)-1
    assert n == 3**m and p.slots == 2*n-1
    work = sum(w**3*c for w,c in p.widths.items())
    assert work == (11*n-9)//2-3*m
    if n <= 2187:
        a = partner(n)
        b = discover(a)
        assert b.sign == -1
        np.testing.assert_array_equal(b.data,p.data)
        np.testing.assert_allclose((b@b).to_dense(), a@a,atol=1e-9,rtol=0)
    print(n, "rank",rank,"loss beyond zero",losses, "coefficients",p.slots,
          "block work",work,"fit",reads.fit_queries,"check",reads.checked,
          "action error",f"{err:.3g}")
    return p


def timing(n, plan):
    from scipy.linalg import svdvals
    from examples.benchmark import measure, show
    a = partner(n)
    s = plan.singular_values()
    show("NumPy svd (values only)",measure(lambda: np.linalg.svd(a,compute_uv=False),s,3))
    show("SciPy svdvals",measure(lambda: svdvals(a,check_finite=False),s,3))
    show("block singular values after fit",measure(plan.singular_values))
    show("dense discover + block singular values",measure(lambda: discover(a).singular_values(),s))
    show("integer rank from known table only",measure(lambda: partner_rank(table(n))))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("keep assertions enabled")
    for n in [81,243,729,2187,6561]:
        model = check(n)
        if "--time" in sys.argv and n <= 729:
            timing(n,model)
    assert discover(partner(81,ordinary=True)) is None
