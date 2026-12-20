"""Recompute C - A^3 from integer ghosts. Run at the repository root.

The saved graph selects words. No graph entry supplies a coefficient.
Use --csv to save the measurements. Default output is a compact summary.
"""
import argparse
import csv
from collections import Counter
from fractions import Fraction
from multiprocessing import Pool
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "lean" / "tools"))
from zero_search import candidates, responses, order, PAIRS

GRAPH = [tuple(map(int, line.split())) for line in
         (PAIRS / "pairs243.txt").read_text().splitlines()]


def walk(word):
    i = 0
    for digit in word:
        i = GRAPH[i][2 + int(digit)]
    return i


def graph_check():
    # Inspect all incoming paths, including paths that differ from the
    # shortest word representing a particular vertex.
    incoming = [[] for _ in GRAPH]
    for i, row in enumerate(GRAPH):
        for digit, j in enumerate(row[2:]):
            incoming[j].append((i, str(digit)))
    paths = [(i, "", i) for i, (d, e, *_) in enumerate(GRAPH) if d > e]
    print("Selected vertices:", len(paths))
    for _ in range(3):
        assert all(i != 0 for i, _, _ in paths)
        paths = [(j, b + tail, k) for i, tail, k in paths for j, b in incoming[i]]
    for i, tail, k in paths:
        m, n = GRAPH[i][:2]
        d, e = GRAPH[k][:2]
        assert tail in ("011", "022") and n == 2*m and e == 6*m
        assert i != 0 and all(digit != "0" for _, digit in incoming[i])
        if d < 244:
            assert 6*m < d < 9*m
    print("Three-edge paths:", sorted(Counter(t for _, t, _ in paths).items()))
    print("Paths to exact d:", sum(GRAPH[k][0] < 244 for _, _, k in paths))


def select():
    baseline = {w for _, w, _ in candidates(GRAPH)}
    frontier = [("", 0)]
    for _ in range(10):
        frontier = [(w + str(b), j) for w, i in frontier
                    for b, j in enumerate(GRAPH[i][2:])]
    extra = {w for w, i in frontier if GRAPH[i][0] > GRAPH[i][1]}
    unknown = sum(GRAPH[i][:2] == (244, 244) for _, i in frontier)
    print("Length 10 with both labels capped, excluded:", unknown)
    print("Original, length 10, overlap:", len(baseline), len(extra), len(baseline & extra))
    # Two repeated-block families, in particular two double-overflow parents.
    probes = {"10"*(k-1) + tail for k in (5, 6) for tail in ("1022", "2011")}
    print("Additional repeated-block words:", len(probes - (baseline | extra)))
    return sorted(baseline | extra | probes, key=lambda w: (len(w), w))


def mul(a, b):
    c = [0] * len(a)
    terms = [(j, y) for j, y in enumerate(b) if y]
    for i, x in enumerate(a):
        if x:
            for j, y in terms:
                if i+j >= len(a):
                    break
                c[i+j] += x*y
    return [z % 3 for z in c]


def sub(a, b):
    return [(x-y) % 3 for x, y in zip(a, b)]


def sign(c):
    return -1 if c == 2 else c


def difference_row(y):
    """Recover y - V(y) using integral ghost congruences through the last supplied coordinate."""
    size = len(y[0])
    modulus = 3**len(y)
    # Pack nonnegative coefficients. Every convolution coefficient is
    # smaller than this radix, even before reducing the product.
    bits = (size * modulus**2).bit_length()
    mask = (1 << bits) - 1

    def pack(row):
        return sum(z << (bits*i) for i,z in enumerate(row))

    def unpack(n):
        return [((n >> (bits*i)) & mask) % modulus for i in range(size)]

    def cube(n):
        return pack(unpack(pack(unpack(n*n)) * n))

    inputs, outputs, row = [], [], []
    previous = [0]*size
    for k, yi in enumerate(y):
        inputs = [cube(n) for n in inputs] + [pack(yi)]
        outputs = [cube(n) for n in outputs]
        q = 3**k
        ghost = [sum(3**i * c for i, c in enumerate(col)) for col in zip(*map(unpack, inputs))]
        remainder = [a-3*b for a,b in zip(ghost,previous)]
        for i, value in enumerate(outputs):
            remainder = [a-3**i*b for a,b in zip(remainder,unpack(value))]
        assert all(c % q == 0 for c in remainder)
        row.append([c // q % 3 for c in remainder])
        outputs.append(pack(row[-1]))
        previous = ghost
    return row


def frobenius(f):
    return [f[i//3] if i % 3 == 0 else 0 for i in range(len(f))]


def check_input(prefix):
    m = GRAPH[walk(prefix)][0]
    N = 21*m
    y = list(responses(prefix + "000", N))[-5:]
    x, j, u, v, ell = difference_row(y)
    assert order(x) == m and order(j) >= 3*m and order(u) >= 6*m, prefix
    assert order(sub(v, frobenius(j))) > 9*m, prefix
    assert order(sub(ell, frobenius(u))) > 21*m, prefix
    assert order(v) >= 9*m and order(ell) >= 18*m, prefix


def measure(w):
    D, E = GRAPH[walk(w)][:2]
    assert D > E or D == E == 244
    # Truncation is inclusive. Expand if either d or the target is out of range.
    N = (7*E + 1)//2
    while N <= 5000:
        rows = list(responses(w + "0", N))
        prefix, _, a, y, z = rows[-5:]
        b, child_b = sub(y, a), sub(z, y)
        m, d, e = order(prefix), order(a), order(b)
        if max(d + 2*e, (7*e + 1)//2, m) <= N:
            break
        N *= 2
    else:
        raise ArithmeticError(f"insufficient precision for {w}")
    assert (min(244, d), min(244, e)) == (D, E) and d > e
    q = d + 2*e
    c = [(a0+b0) % 3 for a0,b0 in zip(child_b, mul(mul(a,b),y))]
    cube = [a[i//3] if i%3 == 0 else 0 for i in range(N+1)]
    difference = sub(c, cube)
    k = order(difference)
    assert (order(y), order(child_b), child_b[q]) == (e, q, -a[d] % 3), w
    assert e == 6*m and k == 21*m and k <= N and difference[k] == prefix[m], w
    assert 6*m < d < 9*m and order(c) > q, w
    assert w.endswith(("011", "022")) and GRAPH[walk(w[:-3])][:2] == (m, 2*m)
    # A lower bound above the cutoff is not an exact order.
    # An empty order field means vanishing through N, never a claim of infinity.
    return dict(word=w, m=m, d=d, e=e, child_e=q, cutoff=N,
                C_order=order(c) if order(c) <= N else "",
                difference_order=k, difference_sign=sign(difference[k]),
                prefix_sign=sign(prefix[m]), slack=9*m-d)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=1)
    parser.add_argument("--csv", type=Path)
    args = parser.parse_args()
    if not __debug__:
        raise SystemExit("Enable Python assertions.")
    graph_check()
    words = select()
    with Pool(args.jobs) as pool:
        data = pool.map(measure, words)
        prefixes = sorted({w[:-2] for w in words})
        pool.map(check_input, prefixes)
        print("Inputs satisfying the block hypotheses:", len(prefixes))
    print("Distinct words:", len(data))
    print("Endings:", sorted(Counter(r['word'][-3:] for r in data).items()))
    print("Max child e, max difference order:", max(r['child_e'] for r in data),
          max(r['difference_order'] for r in data))
    print("Max d/e:", max(Fraction(r['d'], r['e']) for r in data))
    print("Minimum 9m-d:", min(r['slack'] for r in data))
    print("C beyond cutoff:", sum(r['C_order'] == "" for r in data))
    if args.csv:
        with args.csv.open("w", newline="") as f:
            out = csv.DictWriter(f, list(data[0]), lineterminator="\n")
            out.writeheader()
            out.writerows(data)


if __name__ == "__main__":
    main()
