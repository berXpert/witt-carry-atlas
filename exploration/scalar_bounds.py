"""Check both signs against exact binomial coefficients, including the next term."""
import argparse
from math import comb


def choose_row(n, stop):
    """Yield binom(n,k) for 1 <= k <= stop, including zero beyond n."""
    value = 1
    for k in range(1, stop + 1):
        value, rem = divmod(value * (n + 1 - k), k)
        assert rem == 0
        yield value


def check(r):
    q = 3**(r//2)
    n = 3**r
    lead = (4 if r%2 else 2)*q
    edge = (5 if r%2 else 3)*q
    stop = edge + int(r == 2)
    # Work modulo 3 times the common denominator 3n. A discrepancy
    # divisible by 9n means the rational difference belongs to 3 Z.
    hits = {1: [], -1: []}
    rows = zip(choose_row(n, stop), choose_row(3*n, stop))
    for k, (lo, hi) in enumerate(rows, 1):
        if r <= 7:
            assert k*lo == n*comb(n-1,k-1)
        for b in hits:
            # Treat absent terms separately, including r=1, k=4,5.
            upper = hi*b**(3*n-k) if hi else 0
            lower = lo*b**(n-k) if lo else 0
            num = upper-3*lower
            expected = 0
            if k == lead:
                expected = (-1)**r*b
            if k == stop:
                expected = -b if r == 2 else -1
            assert (num - 3*n*expected) % (9*n) == 0, (r,b,k)
            if num % (9*n):
                hits[b].append(k)
    assert all(v == [lead, stop] for v in hits.values())
    # Independent direct checks at exceptional indices, including 3q.
    for k in (q, 2*q, 3*q, lead, stop):
        assert k*comb(n,k) == n*comb(n-1,k-1)
        assert k*comb(3*n,k) == 3*n*comb(3*n-1,k-1)
    return lead, stop


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--last", type=int, default=15)
    args = parser.parse_args()
    if args.last < 1:
        parser.error("--last must be positive")
    count = 0
    for r in range(1, args.last+1):
        lead, stop = check(r)
        count += 2*stop
        print(f"r={r:2d}   first={lead:5d}   next={stop:5d}")
    print("Positive-degree coefficients checked across both signs:", count)
