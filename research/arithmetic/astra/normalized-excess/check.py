"""All-length pair search plus direct integral ghost tests. Run from repo root."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from runpy import run_path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
Machine = run_path(str(ROOT / "exploration/coverage08.py"))["Machine"]
binomial = run_path(str(HERE.parent / "binomial/check.py"))
read, data, excess = (binomial[k] for k in ("read", "data", "excess"))


def spectrum(d, e, h):
    graph = [tuple(map(int, line.split())) for line in
             (ROOT / "ternary/pairs/pairs243.txt").read_text().splitlines()]
    good = {i for i, v in enumerate(graph) if v[:2] == (d, e)}
    parents = defaultdict(set)
    for i, v in enumerate(graph):
        for j in v[2:]:
            parents[j].add(i)
    queue = list(good)
    for j in queue:
        queue.extend(parents[j] - good)
        good.update(parents[j])
    m = Machine(e+h)
    states = [(0, m.root, "")]
    seen = {(0, m.root, False)}
    hits = {}
    targets = 0
    for i, state, w in states:
        children = m.step(state)
        assert m.labels(state, children) == tuple(min(m.k+1, z) for z in graph[i][:2])
        if graph[i][:2] == (d, e) and w:
            targets += 1
            x = m.lift(state[0])
            y = m.lift(children[0][0])
            pair = (x, tuple((b-a) % 3 for a, b in zip(x, y)))
            _, _, u, v = data(pair)
            j = excess(pair, h)
            assert j, (w,d,e,h)
            hits.setdefault((u, v, j), w)
        for c, (z, child) in enumerate(zip(graph[i][2:], children)):
            key = (z, child, True)
            if z in good and key not in seen:
                seen.add(key)
                states.append((z, child, w+str(c)))
    m.correction.cache_clear()
    print((d,e), "cap", e+h, "vertices", len(good), "product", len(states),
          "terminal", targets, "signed spectrum", hits, flush=True)
    return hits


def threshold(r):
    return (r-1)/2 if r.numerator % 3 else (3-r)/2


def direct():
    words = {"".join(w): 256 for n in range(1, 8)
             for w in product("012", repeat=n) if w[-1] != "0"}
    seeds = {}
    for w, pair in read(words).items():
        d,e,u,v = data(pair)
        if 3*d < 2*e < 4*d:
            j = excess(pair, d)
            assert j, w
            seeds[w] = d,e,u,v,j
    high = defaultdict(int)
    jobs = {}
    for w, (d,e,u,v,j) in seeds.items():
        r = F(e,d)
        if j >= d*threshold(r):
            high[r] += 1
        for n in (1,2,3):
            for tail in product("12", repeat=2*n):
                jobs[w+"".join(tail)] = max(jobs.get(w+"".join(tail),0),
                                              3**n*(e+d))
    print("unit-ending lengths 1..7 cap 256", len(words), "band", len(seeds),
          "high", {str(k):v for k,v in sorted(high.items())}, flush=True)
    tests = isolated = ties = strict = 0
    rows = read(jobs)
    for w, (d,e,u,v,j) in seeds.items():
        r = F(e,d)
        bound = threshold(r)*d
        a,b = r.numerator, r.denominator
        def part(x):
            return 3*part(x//3) if x % 3 == 0 else 1
        forced = min(part(a)*(2*e-3*d), part(b)*3*(2*d-e))
        for n in (1,2,3):
            f = 3**n
            for tail in product("12", repeat=2*n):
                z = w+"".join(tail)
                pair = rows[z]
                assert data(pair) == (d*f,e*f,u,v)
                k = excess(pair, min(d*f, int(f*bound)+1))
                if j >= bound:
                    assert k and k < f*bound, (z,k,bound)
                    isolated += 1
                if n == 1:
                    if forced == 3*j:
                        assert not k or k >= forced
                        ties += 1
                    else:
                        assert k == min(forced,3*j), (z,k,forced,3*j)
                        strict += 1
                tests += 1
    print("1..3 pairs", tests, "high-input tests", isolated,
          "one-pair strict", strict, "ties", ties, "max cap", max(jobs.values()))


def families():
    jobs = {}
    expected = {}
    for m,n in [(0,0),(0,1),(0,2),(1,0)]:
        for c in "12":
            w = "10220011"+"011011"*m+"011"+"12"*n+"0"+c*2
            j = 9**(m+1)*3**n
            scale = 18**(m+1)*3**n
            jobs[w] = 72*scale+j
            expected[w] = (63*scale,72*scale,-1,1 if c=="2" else -1,j)
    for w,pair in read(jobs).items():
        d,e,u,v,j = expected[w]
        assert (*data(pair),excess(pair,j)) == expected[w]
        print(w, "signed orders and J", expected[w], "J/d", F(j,d), "cap", jobs[w])


def fixed():
    for i in (1,2,3):
        d,e = 63*i,72*i
        hits = spectrum(d,e,6)
        for (u,v,j), w in hits.items():
            pair = read({w:e+6})[w]
            assert (*data(pair),excess(pair,6)) == (d,e,u,v,j)


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit("Use Python with assertions and pass the compiled fast_suffix binary")
    direct()
    families()
    fixed()
