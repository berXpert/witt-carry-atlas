"""Every prescribed mask, using the deep graph and a rational discount."""

from fractions import Fraction as F

import numpy as np

from certificate import log_bounds
from continuation import digit_graph
from deeper import blocks
from fibers import fold
from sharp import contexts, kernels, search, verify

RATE = F(247, 125)


def test(D):
    R = np.unique(D[:, 0])
    R = R[R >= 0]
    assert len(D) == 2717 and len(R) == 293 and R[0] == 0
    args = (*contexts("deep_contexts.txt", False), *kernels(D, R, RATE))
    assert len(args[0]) == 9586 and not np.any(args[2])
    verify(*args, search(*args, discount=RATE))
    assert log_bounds(RATE)[0] / log_bounds(2)[1] > F("0.98258294")
    print("at least (247/125)^s assignments, over 0.98258294 bits per sign")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    test(fold(digit_graph(blocks()[1])[1]))
