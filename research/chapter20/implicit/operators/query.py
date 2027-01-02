"""Look up exact elements of the weighted 2^128 square in large.py."""
import argparse
import numpy as np

from atlas import CrossProduct, Plan, profile
from large import LENGTH, DEPTH, N, ROW, OTHER


def decode(s):
    if s.isdecimal() and int(s) < N:
        x = int(s)
        return "".join("ABCD"[x // 4**i % 4] for i in reversed(range(LENGTH)))
    if len(s) == LENGTH and all(c in "ABCD" for c in s.upper()):
        return s.upper()
    raise argparse.ArgumentTypeError(f"enter a 64-letter ABCD word or an integer 0..{N-1}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("left", nargs="?", type=decode, default=ROW)
    parser.add_argument("right", nargs="?", type=decode, default=OTHER)
    parser.add_argument("--depth", type=int, choices=range(1, 10), default=DEPTH)
    opts = parser.parse_args()
    plan = Plan(opts.depth)
    x, y = plan.key(opts.left), plan.key(opts.right)
    local = [[1 + (k + i) % 4 for i in range(4)] for k in range(LENGTH)]
    mass = plan.factor_bins(local, suffix=True)
    a = [1] * (opts.depth + 1)
    b = [3**k for k in range(opts.depth + 1)]
    cross = CrossProduct(mass, a, b)
    for w, key in [(opts.left, x), (opts.right, y)]:
        print(w, "prefix slope", np.base_repr(key, base=3).zfill(opts.depth))
    print("K w at left", mass[x])
    print("H_a w at left", profile(mass, a)[x])
    print("H_a diag(w) H_b^T at left,right", cross.entry(x, y))


if __name__ == "__main__":
    main()
