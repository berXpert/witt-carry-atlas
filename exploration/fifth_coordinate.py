"""Check E-C^3 at descending ternary words. The GMP helper is optional."""
import argparse
import csv
from collections import Counter
from pathlib import Path
from subprocess import Popen, PIPE

from descending import GRAPH, difference_row, frobenius, order, responses, sub


def reference(word, cap, count):
    return difference_row(list(responses(word + "0"*(count-2), cap))[-count:])


def accelerated(proc, word, cap, count):
    print(word or "-", cap, count, file=proc.stdin, flush=True)
    rows = [list(map(int, row)) for row in proc.stdout.readline().split()]
    assert len(rows) == count and all(len(r) == cap+1 for r in rows)
    return rows


def check(r, compute):
    w = r["word"]
    d, e, m = (int(r[k]) for k in ("d", "e", "m"))
    n = 9*e
    assert w.endswith(("11", "22")) and e == 6*m and d > e > 0, w
    a, b, c, fourth, fifth = compute(w, n, 5)
    assert (order(a), order(b)) == (d, e), w
    assert 2*order(sub(c, frobenius(a))) == 7*e, w
    assert 2*order(sub(fourth, frobenius(b))) == 9*e, w
    gap = sub(fifth, frobenius(c))
    assert gap[11*e//2] == gap[13*e//2] == 0, w
    assert order(gap) == n and gap[n] == b[e] == -int(w[-1]) % 3, w
    assert order(c) > 3*e and order(fifth) == n, w
    x, j, u, v, ell, h, i = compute(w[:-2], n, 7)
    assert order(x) == m and all(order(f) >= k*m for f, k in
        zip((j,u,v,ell,h,i), (3,6,9,18,27,54))), w
    assert order(sub(i, frobenius(ell))) > n, w
    return gap[n]


def run(rows, compute):
    signs = Counter(check(r, compute) for r in rows)
    print("Fifth-coordinate checks:", sum(signs.values()), "positive:", signs[1], "negative:", signs[2])


def overflow(compute):
    # Revisit all depth-ten paths with both graph labels above 243.
    frontier = [("", 0)]
    for _ in range(10):
        frontier = [(w+str(b), j) for w, i in frontier
                    for b, j in enumerate(GRAPH[i][2:])]
    extra = []
    screened = 0
    for word, i in frontier:
        if GRAPH[i][:2] != (244, 244):
            continue
        screened += 1
        cap = 512
        while True:
            a, b = compute(word, cap, 2)
            d, e = order(a), order(b)
            if max(d,e) <= cap:
                break
            cap *= 2
            if cap >= 65536:
                raise ArithmeticError(f"precision exhausted at {word}")
        assert min(d,e) > 243
        if d > e:
            extra.append(dict(word=word, d=d, e=e, m=e//6))
    print("Double-overflow paths:", screened, "descending:", len(extra), flush=True)
    return extra


def sixth_probe(rows, compute):
    # This is a separate observation, restricted to small e.
    data = Counter()
    for row in rows:
        e = int(row["e"])
        if e > 48:
            continue
        w = row["word"]
        a, b, c, fourth, fifth, sixth = compute(w, 32*e, 6)
        gap = sub(sixth, frobenius(fourth))
        k = order(c)
        q = 18*e+3*k
        assert order(a) == int(row["d"]) and order(b) == e, w
        assert q <= 32*e and order(gap) == q and gap[q] == -c[k] % 3, w
        data[(q, e)] += 1
    print("Sixth-coordinate probes with e <= 48:", sum(data.values()))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fast", help="path to the optional compiled fast_suffix helper")
    parser.add_argument("--limit", type=int, help="check only the first N words")
    parser.add_argument("--extra", action="store_true",
                        help="run the overflow and sixth-coordinate checks instead")
    args = parser.parse_args()
    if args.extra and args.limit is not None:
        parser.error("--limit only applies to the original sample")
    with Path(__file__).with_name("descending.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))[:args.limit]
    assert rows and len({r["word"] for r in rows}) == len(rows)
    def experiment(compute):
        if args.extra:
            extra = overflow(compute)
            assert {r["word"] for r in rows}.isdisjoint(r["word"] for r in extra)
            run(extra, compute)
            sixth_probe(rows, compute)
        else:
            run(rows, compute)

    if not args.fast:
        experiment(reference)
    else:
        with Popen([args.fast], stdin=PIPE, stdout=PIPE, text=True) as proc:
            def fast(word, cap, count):
                return accelerated(proc, word, cap, count)
            for word in ("", "10", "1022", "2011", "101022", "102011", "1020102011"):
                for count in (5, 7):
                    assert fast(word, 147, count) == reference(word, 147, count)
            print("14 reference comparisons passed", flush=True)
            experiment(fast)
