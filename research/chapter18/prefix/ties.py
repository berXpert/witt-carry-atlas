"""Compare depth-72 ties, their delayed children and the same two signed returns."""
from collections import Counter
from pathlib import Path
from runpy import run_path
from subprocess import check_output
import sys

HERE = Path(__file__).resolve().parent
arc = run_path(str(HERE.parent / "arcs/check.py"))
power, first = arc["power"], arc["first"]


def prefixes():
    graph = [tuple(map(int, line.split())) for line in
             (HERE.parents[2]/"ternary/pairs/pairs243.txt").read_text().splitlines()]

    def walk(i, w):
        if graph[i][:2] == (234, 216):
            yield w
        if len(w) < 10:
            for digit, j in enumerate(graph[i][2:]):
                yield from walk(j, w+str(digit))
    return list(walk(0, ""))


def load(driver, words):
    request = "".join(f"{w} {cap} 2\n" for w, cap in words.items())
    lines = check_output([driver], input=request, text=True).splitlines()
    assert len(lines) == len(words)
    for (w, cap), line in zip(words.items(), lines):
        a, b = (list(map(int, t)) for t in line.split())
        assert len(a) == len(b) == cap+1
        yield w, (a, b)


def residual(a, b, sign):
    assert first(a)[0] == 1134 and first(b) == (1296, sign)
    u, v = power(a[1134:1161], 8, 3), power(b[1296:], 7, 3)
    assert first([y+sign*x for x, y in zip(u, v)]) == (0, -sign)
    return first([y-sign*x for x, y in zip(u, v)])


def main(driver):
    words = prefixes()
    assert len(words) == 52 and all(len(w) == 10 for w in words)
    jobs = {}
    for v in words:
        jobs[v[:-1]] = 234
        jobs[v] = 242
        jobs[v+"0011"] = jobs[v+"0022"] = 1322
    rows = dict(load(driver, jobs))
    reader = arc["ghost_reader"](1322)
    counts = Counter()
    windows = {}
    print("v alpha beta gamma z6 y6 y8 J c11 c22")
    for v in words:
        a, b = rows[v[:-1]]
        d, alpha = first(a)
        e, beta = first(b)
        assert (d, e) == (72, 144) and beta % 3 == int(v[-1])
        delayed = [(r-beta*q) % 3 for r, q in zip(b, power(a, 2, 3))]
        av, bv = rows[v]
        dv, gamma = first(av)
        assert first(delayed) == (dv, gamma) and dv == 234 and first(bv)[0] == 216
        z = [alpha*r % 3 for r in a[d:d+9]]
        y = [gamma*r % 3 for r in av[dv:dv+9]]
        plus, minus = rows[v+"0011"], rows[v+"0022"]
        j, c = residual(*plus, -1)
        assert residual(*minus, 1) == (j, -c)
        if j > 24:
            for suffix in ("0011", "0022"):
                w = v+suffix
                assert reader(w) == rows[w]
        windows[v] = (alpha, beta, gamma, z, y, j)
        # Through 26, x^9 = 1 since z has no terms below degree 1.
        # F^3 - delta*t^18*y^25 needs only F and y through 8.
        p = power(y, 8, 3)
        f = [(int(i == 0) - sum(z[h]*p[i-h] for h in range(i+1))) % 3
             for i in range(9)]
        g = power(y, 25, 3)
        lead = first([(f[i//3] if i%3 == 0 else 0)
                      - (alpha*gamma*g[i-18] if i>=18 else 0)
                      for i in range(27)])
        assert lead == (j, -c)
        counts[j] += 1
        print(v, alpha, beta, gamma, z[6], y[6], y[8], j, c, -c)
    l, r = (windows[v] for v in ("1102202011", "1210122011"))
    assert l[:3] == r[:3] == (-1, 1, 1)
    assert l[3][:8] == r[3][:8] and l[4] == r[4]
    assert (l[3][8], r[3][8]) == (1, 0) and (l[5], r[5]) == (24, 26)
    print("histogram", sorted(counts.items()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    main(sys.argv[1])
