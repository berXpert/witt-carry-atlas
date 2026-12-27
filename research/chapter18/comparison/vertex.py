"""All shortest paths to vertex 397, then two signed completions per path."""
from check import PREFIX, Counter, first, load, power, run_path, sys

if not __debug__:
    raise RuntimeError("Enable assertions")
graph, _, paths = run_path(str(PREFIX / "check.py"))["audit"]["load"]()
front = {"": 0}
while 397 not in front.values():
    assert len(next(iter(front))) < 7
    front = {w+str(j): i for w,p in front.items() for j,i in enumerate(graph[p][2:])}
seeds = [w for w,i in front.items() if i == 397]
assert len(seeds) == 22 and len(seeds[0]) == 7
counts = Counter()
for seed, (a,b) in load(sys.argv[1], {w:132 for w in seeds}):
    assert first(a)[0] == 54 and first(b) == (108, 1)
    e = [(r-s) % 3 for r,s in zip(b, power(a,2,3))]
    for w,(x,y) in load(sys.argv[1], {seed+"021102200"+s:11970 for s in ("11","22")}):
        lam = -1 if w[-1] == "1" else 1
        assert first(x)[0] == 10206 and first(y) == (11664, lam)
        p, q = power(x[10206:10513],8,3), power(y[11664:],7,3)
        j,c = first([r-lam*s for r,s in zip(q,p)])
        if lam == -1:
            result = j, lam*c
        assert result == (j, lam*c)
    print(seed, first(a)[1], first(e) if any(e) else ">132", e[132], result, flush=True)
    counts[j] += 1
print(sorted(counts.items()))
