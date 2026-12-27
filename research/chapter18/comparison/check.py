"""Compare starting ties and direct signed completions of the frozen 298 paths."""
from collections import Counter
from pathlib import Path
from runpy import run_path
import sys

PREFIX = Path(__file__).resolve().parents[1] / "prefix"
ties = run_path(str(PREFIX / "ties.py"))
first, power, load = (ties[key] for key in ("first", "power", "load"))


def prediction(a, b, k):
    # Multiply by g^3 to avoid division, then strip order 3k and leading sign.
    t = b[2*k]
    g = [(t*(x+y)) % 3 for x, y in zip(a, b)]
    e = [(t*y-x) % 3 for x, y in zip(power(a, 2, 3), b)]
    error = first(e) if any(e) else None
    p = power(g, 7, 3)
    q = power(e, 3, 3)
    r = power(g, 5, 3)
    for i in range(6*k, 3*k+13*k//3+1):
        mixed = sum(e[j]*r[i-j] for j in range(2*k, i-5*k+1))
        c = (-(p[i]+q[i]+mixed)*g[k]) % 3
        if c:
            return error, (i-3*k, 1 if c == 1 else -1)
    return error, None


def precursor(driver, jobs):
    # Independently compare the two normalized units as in prefix/follow.py.
    for v, (a, b) in load(driver, {v: 41*row[0] for v, row in jobs.items()}):
        k = jobs[v][0]
        h = 13*k//3
        d, alpha = first(a)
        e, beta = first(b)
        assert (d, e) == (39*k, 36*k)
        x = [(r+s)*beta % 3 for r,s in zip(a[e:e+h+1], b[e:e+h+1])]
        y = [r*alpha % 3 for r in a[d:d+h//3+1]]
        q = power(y, 8, 3)
        yield v, first([r - (q[i//3] if i%3 == 0 else 0)
                        for i,r in enumerate(power(x, 26, 3))])


def main(driver, direct):
    graph, _, paths = run_path(str(PREFIX / "check.py"))["audit"]["load"]()
    seeds = {w: graph[i][0] for i, w in paths.items()
             if graph[i][1] == 2*graph[i][0] and graph[i][0] % 3 == 0}
    assert len(seeds) == 298
    jobs = {}
    for w, (a, b) in load(driver, {w: 22*k//3 for w, k in seeds.items()}):
        k = seeds[w]
        assert first(a)[0] == k and first(b)[0] == 2*k
        slow = str(b[2*k])
        fast = str(3-b[2*k])
        v = w+"0"+fast+slow*2+"0"+fast*2
        error, predicted = prediction(a, b, k)
        sign = 1 if (a[k]*b[2*k]) % 3 == 1 else -1
        jobs[v] = k, sign, error, predicted
    print(len(jobs), max(map(len,jobs)), max(seeds.values()), flush=True)
    counts = Counter()
    for v, actual in precursor(driver, jobs):
        k, sign, error, predicted = jobs[v]
        j = actual[0]
        h = 13*k//3
        m = 7*k//3
        category = ("late" if not error or error[0] > m else
                    "early" if error[0] < m else
                    "match" if error[1] == -sign else "wrong")
        if direct:
            for w, (a, b) in load(driver, {v+s: 216*k+h for s in ("0011","0022")}):
                lam = -1 if w[-1] == "1" else 1
                assert first(a)[0] == 189*k and first(b) == (216*k, lam)
                x = power(a[189*k:189*k+h+1], 8, 3)
                y = power(b[216*k:], 7, 3)
                j, c = first([r-lam*s for r, s in zip(y, x)])
                assert actual == (j, lam*c)
        counts[category, "equal" if j == h else "lower", actual == predicted] += 1
        if j == h or actual != predicted or category == "match":
            print(v, k, sign, error, category, predicted, actual, flush=True)
    for key, n in sorted(counts.items()):
        print(*key, n)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    assert sys.argv[2:] in ([], ["--direct"])
    main(sys.argv[1], bool(sys.argv[2:]))
