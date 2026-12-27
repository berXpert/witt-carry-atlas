"""18.5. Run with the compiled exploration/fast_suffix.cpp as argument."""
from fractions import Fraction
from math import comb
from pathlib import Path
from subprocess import check_output
import sys

BASE = Path(__file__).resolve().parent


def scalar_tests():
    def D(j, b, i):
        def F(n):
            return Fraction(comb(n, i)*b**(n-i), n) if i <= n else 0
        return F(3**(j+1)) - F(3**j)
    for j, b, end, terms in [(0, -1, 10, {9: Fraction(-1, 3), 10: 1}),
                              (1, 0, 10, {9: Fraction(1, 3)}),
                              (2, -1, 28, {27: -1})]:
        for i in range(1, end+1):
            delta = D(j+2, b, i) - (D(j, b, i//3) if i % 3 == 0 else 0)
            assert (delta - terms.get(i, 0)).numerator % 3 == 0
    print("scalar checks", 10+10+28)


def read(words):
    data = "".join(f"{w or '-'} {cap} 2\n" for w, cap in words.items())
    lines = check_output([sys.argv[1]], text=True, input=data).splitlines()
    assert len(words) == len(lines)
    rows = {}
    for (word, cap), line in zip(words.items(), lines):
        a, b = (list(map(int, r)) for r in line.split())
        assert len(a) == len(b) == cap+1
        rows[word] = a, b
    return rows


def first(seq):
    for i, x in enumerate(seq):
        if x % 3:
            return i, 1 if x % 3 == 1 else -1
    raise ValueError("no leading term in window")


def power(xs, n):
    out = [1]+[0]*(len(xs)-1)
    for _ in range(n):
        tmp = [0]*len(xs)
        for i, x in enumerate(xs):
            if x:
                for j, y in enumerate(out[:len(xs)-i]):
                    tmp[i+j] += x*y
        out = [x % 3 for x in tmp]
    return out


def trails():
    v = "10211022"
    trail = {v[:n]: 445 for n in range(len(v)+1)}
    for c in "12":
        for n in range(1, 5):
            trail[v+("00"+c+c)[:n]] = 445
    print("prefix d alpha e beta")
    for w, (a, b) in read(trail).items():
        print(w or "-", *first(a), *first(b))
        if w in (v[:-1], v, v+'00'):
            d, alpha = first(a)
            print("N(A) through 12", "".join(str(alpha*x % 3) for x in a[d:d+13]))


def candidates():
    # One breadth-first representative per qualifying edge in the archived graph.
    graph = [list(map(int, l.split())) for l in
             (BASE.parents[2]/"ternary/pairs/pairs243.txt").read_text().splitlines()]
    seen, queue, cases = {0}, [(0, "")], {}
    for i, u in queue:
        d, e, *children = graph[i]
        for digit, j in enumerate(children):
            v = u + str(digit)
            if j not in seen:
                queue.append((j, v))
                seen.add(j)
            if digit and d % 12 == 0 and e == 2*d and 4*graph[j][0] == 13*d:
                assert u[-1] != "0"
                cases[v] = d//12
    assert len(seen) == len(graph)
    for n in range(1, 7):
        cases["10"*n+"211022"] = 2**n
    return cases


def checks():
    cases = candidates()
    rows = read({w: 40*k for v, k in cases.items() for w in [v[:-1], v]})
    jobs = {}
    for v, k in cases.items():
        a, b = rows[v[:-1]]
        f, _ = rows[v]
        d, alpha = first(a)
        m, gamma = first(f)
        assert (d, first(b)[0], m) == (12*k, 24*k, 39*k)
        p = power([alpha*x % 3 for x in a[d:d+k+1]], 13)
        q = power([gamma*x % 3 for x in f[m:m+k+1]], 4)
        collision = p[:k] == q[:k] and (q[k]-p[k]-alpha*gamma) % 3 == 0
        for c in [1, -1]:
            jobs[v+"00"+str(c % 3)*2] = k, c, collision
    finals = read({w: 221*k for w, (k, _, _) in jobs.items()})
    print("word s d alpha e beta lambda I leading J 63J/d collision cap")
    for w, (k, c, collision) in jobs.items():
        a, b = finals[w]
        d, alpha = first(a)
        e, beta = first(b)
        assert (d, e, beta) == (189*k, 216*k, -c)
        x = power(a[d:d+5*k+1], 8)
        y = power(b[e:e+5*k+1], 7)
        for lam in [-c, c]:
            j, leading = first([r-lam*l for l, r in zip(x, y)])
            if lam == -c:
                assert (j > 3*k) == collision
                if w[:-10] in ["10"*n for n in range(1, 7)] and w[-10:-4] == "211022":
                    assert (j, leading) == (4*k, c)
            else:
                assert (j, leading) == (0, c)
            print(w, 3*k, d, alpha, e, beta, lam, 8*d+j, leading, j,
                  Fraction(j, 3*k), int(collision), 221*k)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    scalar_tests()
    trails()
    checks()
