"""Test consecutive zeros on the recorded descending words with integer ghosts."""
import argparse
import csv
from collections import Counter
from fractions import Fraction
from math import gcd
from multiprocessing import Pool
from pathlib import Path

from descending import difference_row, order, responses, sub


def form(d, e):
    return e**2 - 2*d*e - d**2


def check(row):
    w = row["word"]
    d, e = int(row["d"]), int(row["e"])
    # The generator supplies the two extra coordinates for the last difference.
    cap = 7*e
    y = list(responses(w + "0000", cap))[-6:]
    b = [sub(t, s) for s, t in zip(y, y[1:])]
    assert [order(t) for t in y[:5]] == [d, e, e, e, e], w
    q = order(b[1])
    assert [order(t) for t in b] == [e, d+2*e, 3*e, 5*e, 7*e], w
    assert b[1][q] == -y[0][d] % 3 and q == int(row["child_e"]), w
    assert gcd(d, e) == gcd(e, q) and form(e, q) == -form(d, e), w
    assert [b[i][(2*i-1)*e] for i in (2, 3, 4)] == [
        b[0][e], -b[0][e] % 3, b[0][e]], w
    # Only the first two higher-coordinate inequalities are tested.
    a2, b2, c2, h2 = difference_row(y[2:6])
    assert a2 == y[2] and b2 == b[2], w
    assert order(c2) > 5*e and order(h2) > 7*e, w
    return Fraction(q, e)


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
        ratios = Counter(pool.imap_unordered(check, rows, chunksize=2))
    print("Distinct words checked through four zeros:", sum(ratios.values()))
    print("Distinct first-zero ratios:", len(ratios), "range:", min(ratios), max(ratios))
