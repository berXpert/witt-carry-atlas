"""Check the sixth and seventh discrepancies and the prefix hypotheses."""
import argparse
import csv
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from subprocess import Popen, PIPE

from fifth_coordinate import accelerated, frobenius, order, overflow, reference, sub

HERE = Path(__file__).resolve().parent
FIELDS = "word m d e c sixth sixth_sign seventh seventh_sign remainder_cutoff remainder prefix6 prefix7".split()


def product(a, b):
    """Convolution in F_3 through the common cutoff, with unsigned trit inputs."""
    n = len(a)
    assert n == len(b) and 4*n < 2**32
    def pack(v):
        buf = bytearray(4*n)
        buf[::4] = bytes(v)
        return int.from_bytes(buf, "little")
    v = (pack(a)*pack(b)) & ((1 << (32*n))-1)
    import struct
    return [k % 3 for (k,) in struct.iter_unpack("<I", v.to_bytes(4*n, "little"))]


def check(row, compute):
    w, m, d, e = row
    assert w.endswith(("11", "22")) and e == 6*m and d > e > 0, w
    cap = 42*e
    a, b, c, fourth, fifth, sixth, seventh = compute(w, cap, 7)
    k = order(c)
    assert (order(a), order(b)) == (d, e) and 3*e < k < 4*e, w
    assert order(sub(fourth, frobenius(b))) == 27*m, w
    assert order(sub(fifth, frobenius(c))) == 54*m, w
    f = sub(sixth, frobenius(fourth))
    g = sub(seventh, frobenius(fifth))
    q, t = order(f), order(g)
    assert q == 18*e+3*k and (f[q]+c[k]) % 3 == 0, w
    # Cancel the entire candidate polynomial, not only its initial term.
    # B^18 C^3 = (B^6 C)^3, so only one third of the cutoff is needed.
    size = cap//3+1
    b3 = frobenius(b[:size])
    h = product(product(b3, b3), c[:size])
    rem = f[:]
    rem[::3] = [(v+y) % 3 for v, y in zip(f[::3], h)]
    u = order(rem)
    assert u > q, w
    if 2*k < 7*e:
        assert u == 9*e+6*k and (rem[u]+b[e]) % 3 == 0, w
    else:
        if 2*k > 7*e or c[k] != g[t]:
            assert u == 30*e and (rem[u]+b[e]) % 3 == 0, w
        else:
            assert u > 30*e, w
    z = compute(w[:-2], 243*m, 9)
    assert order(z[0]) == m
    assert all(order(s) >= m*i for s,i in zip(z, (1,3,6,9,18,27,54,81,162))), w
    h6,h7,h8 = [order(sub(z[i],frobenius(z[i-2]))) for i in (6,7,8)]
    assert h6 > 72*m and h7 > 180*m and h8 > 243*m, w
    assert t == 243*m and g[t] == z[0][m], w
    z0 = z[0][m]
    t0 = sub(z[1], [(int(w[-1])*v) % 3 for v in product(z[0],z[0])])
    assert order(sub(frobenius(t0), b[:len(t0)])) >= 8*m, w
    # Compare every coefficient through 30e in the stronger formula.
    # A single third of the trits supplies all Frobenius multiples.
    stop = 30*e+1
    def times(a, b):
        return product(a[:stop], b[:stop])
    b3 = frobenius(b[:stop])
    b6 = times(b3, b3)
    b9 = frobenius(b3)
    c3 = frobenius(c[:stop])
    u0 = sub(fourth[:stop], b3)
    y = times(b6, u0)
    z = sub(c3, y)
    correction = sub(times(y, times(c3, c3)), times(b9, times(z,z)))
    assert rem[:stop] == correction, w
    assert order(u0) == 27*m and u0[27*m] == z0, w
    def sign(v):
        return -1 if v == 2 else v
    return (w, m, d, e, k, q, sign(f[q]), t, sign(g[t]), cap,
            u if u <= cap else "", h6 if h6 <= 243*m else "", h7 if h7 <= 243*m else "")


def batch(args):
    path, rows = args
    if not path:
        return [check(r, reference) for r in rows]
    with Popen([path], stdin=PIPE, stdout=PIPE, text=True) as proc:
        def compute(*a):
            return accelerated(proc, *a)
        return [check(r, compute) for r in rows]


def sample(fast, limit):
    with (HERE/"descending.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))
    if fast:
        with Popen([fast], stdin=PIPE, stdout=PIPE, text=True) as proc:
            def compute(*a):
                return accelerated(proc, *a)
            for w in ("", "10", "1022", "101022", "121011", "1020102011"):
                for k in (2, 7, 9):
                    assert compute(w, 147, k) == reference(w, 147, k)
            if not limit:
                rows += overflow(compute)
    elif not limit:
        rows += overflow(reference)
    rows = [(r['word'], int(r['m']), int(r['d']), int(r['e'])) for r in rows[:limit]]
    assert len({r[0] for r in rows}) == len(rows)
    return rows


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--fast", help="path to compiled fast_suffix")
    p.add_argument("--jobs", type=int, default=1)
    p.add_argument("--limit", type=int, help="first N original words only")
    p.add_argument("--csv", type=Path, help="write measurements to this file")
    args = p.parse_args()
    rows = sample(args.fast, args.limit)
    assert rows and args.jobs > 0
    with ProcessPoolExecutor(args.jobs) as pool:
        tasks = [(args.fast, rows[i::args.jobs]) for i in range(args.jobs)]
        result = [r for part in pool.map(batch, tasks) for r in part]
    result.sort(key=lambda r: (len(r[0]),r[0]))
    print("Words:", len(result), "seventh signs:", Counter(r[8] for r in result))
    print("Seventh sign differs from last digit:", sum(r[8]%3 != int(r[0][-1]) for r in result))
    print("Below, at, above c=7e/2:", [sum((2*r[4]-7*r[3])*s>0 if s else 2*r[4]==7*r[3]
                                           for r in result) for s in (-1,0,1)])
    if args.csv:
        with args.csv.open("w", newline="") as f:
            out = csv.writer(f, lineterminator=chr(10))
            out.writerow(FIELDS)
            out.writerows(result)
