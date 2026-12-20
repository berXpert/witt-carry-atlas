"""Check the fourth difference coordinate at w=zbb and the sixth input at z."""
import argparse
import csv
from collections import Counter
from multiprocessing import Pool
from pathlib import Path

from descending import difference_row, frobenius, order, responses, sub


def check(row):
    w = row["word"]
    d, e, m = [int(row[k]) for k in ("d", "e", "m")]
    assert w.endswith(("11", "22")) and e == 6*m and d > e > 0, w
    # The sixth prefix coordinate has index 5. It needs precision 3^6.
    n = 27*m
    z = w[:-2]
    x, j, u, v, ell, h = difference_row(list(responses(z + "0000", n))[-6:])
    assert order(x) == m and order(j) >= 3*m and order(u) >= 6*m, w
    assert order(v) >= 9*m and order(ell) >= 18*m and order(h) >= n, w
    assert order(sub(h, frobenius(v))) > n, w
    # Recompute independently at the descendant through the second-zero correction.
    end = d + 4*e
    y = list(responses(w + "00", end))[-4:]
    a, b, c, fourth = difference_row(y)
    assert (order(a), order(b)) == (d, e) and order(c) > d + 2*e, w
    b2 = sub(y[3], y[2])
    correction = sub(b2, fourth)
    assert order(correction) == end and correction[end] == a[d], w
    gap = sub(fourth, frobenius(b))
    assert order(gap) == n and gap[n] == x[m], w
    assert order(sub(b2, frobenius(b))) == n and b2[3*e] == b[e], w
    return x[m]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=1)
    args = parser.parse_args()
    with Path(__file__).with_name("descending.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))
    assert len({r["word"] for r in rows}) == len(rows)
    with Pool(args.jobs) as pool:
        signs = Counter(pool.imap_unordered(check, rows, chunksize=2))
    print("Fourth-coordinate checks:", sum(signs.values()), "positive:", signs[1], "negative:", signs[2])
