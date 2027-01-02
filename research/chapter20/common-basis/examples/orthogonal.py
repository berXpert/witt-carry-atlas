"""Learn on two modular Chapter 20 matrices and predict 52 more.

From the common-basis package folder run PYTHONPATH=. python3 -B examples/orthogonal.py
"""
from pathlib import Path

import numpy as np

from wittcommon.orthogonal import discover


def data():
    source = Path(__file__).resolve().parents[2] / "data" / "81.csv"
    a = np.loadtxt(source, delimiter=",")
    i = np.arange(len(a))
    products = i[:,None] * i
    f = a[1].copy()

    def partner(k):
        return f[k * products % len(a)]

    np.testing.assert_array_equal(partner(1), a)
    return partner


def predict(plan, period, cutoff):
    """Recover A P**t from A and AP by recurrence on the fitted blocks."""
    for member in plan.unit_sequence(period,cutoff=cutoff):
        yield tuple(b[0] for b in member.blocks)


def check():
    partner = data()
    a, b = partner(1), partner(2)
    n = len(a)
    units = [pow(2, t, n) for t in range(54)]
    assert set(units) == {i for i in range(n) if i % 3}
    plan = discover([a, b])
    assert plan.widths == (1,)*9 + (2,)*36
    full = plan.extend(partner(u) for u in units[2:])
    assert full is not None
    assert plan.extend([partner(3)]) is None
    cutoff = n * np.finfo(float).eps * np.linalg.norm(a)
    errors = []
    for t, prediction in enumerate(predict(plan, len(units), cutoff)):
        # Reconstruct each prediction explicitly for this small audit.
        dense = np.zeros_like(a)
        offset = 0
        for group in prediction:
            w = group.shape[-1]
            for block in group:
                span = slice(offset, offset+w)
                dense[span,span] = block
                offset += w
        target = partner(units[t])
        residual = plan.basis @ dense @ plan.basis.T - target
        errors.append(np.linalg.norm(residual)/np.linalg.norm(target))
    assert max(errors) < 1e-9
    # The negative control's off-block norm measures the best fit in this Q.
    off = plan.basis.T @ partner(3) @ plan.basis
    offset = 0
    for w in plan.widths:
        off[offset:offset+w,offset:offset+w] = 0
        offset += w
    print("commutator norm", np.linalg.norm(a@b-b@a))
    print("widths", plan.widths.count(1), "singles,", plan.widths.count(2), "pairs")
    print("max relative error, 2 fitted", max(plan.residuals))
    print("max relative error, 52 held out in same basis", max(full.residuals[2:]))
    print("prediction cutoff", cutoff)
    print("max relative error, 52 synthesized", max(errors[2:]))
    print("relative error for excluded k=3", np.linalg.norm(off)/np.linalg.norm(partner(3)))
    print("slots for 2 and 54 members", plan.slots, full.slots)


if __name__ == "__main__":
    check()
