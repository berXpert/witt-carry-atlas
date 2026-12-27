"""Direct replay via Python integer ghosts, without the graph or entrance reductions."""
from pathlib import Path
from runpy import run_path

arc = run_path(str(Path(__file__).resolve().parents[1] / "arcs/check.py"))
pair = arc["ghost_reader"](11904)
first, power = arc["first"], arc["power"]
if not __debug__:
    raise RuntimeError("Enable assertions")

for suffix, lam in (("11", -1), ("22", 1)):
    w = "1212122021102200"+suffix
    a, b = pair(w)
    assert first(a)[0] == 10206 and first(b) == (11664, lam)
    x = power(a[10206:10447], 8, 3)
    y = power(b[11664:], 7, 3)
    j, c = first([r-lam*s for r,s in zip(y,x)])
    print(w, first(a), first(b), lam, j, c, 8*10206+j, flush=True)
    assert j == 240 and c == -lam and 567*j > 13*10206

graph, _, paths = run_path(str(Path(__file__).resolve().parents[1] /
                               "prefix/check.py"))["audit"]["load"]()
for seed, sign in (("1111112", -1), ("1212122", 1)):
    vertex = 0
    for digit in seed:
        vertex = graph[vertex][2+int(digit)]
    assert vertex == 397 and paths[vertex] == "1111112"
    a, b = arc["ghost_reader"](132)(seed)
    g = [(x+y) % 3 for x,y in zip(a,b)]
    e = [(r-s) % 3 for r,s in zip(b, power(a, 2, 3))]
    assert first(b) == (108, 1)
    assert g[54:73] == [2]+[0]*18 and not any(g[:54])
    assert first(e) == (126, 1) and first(e[127:]) == (5, sign)
    print(seed, vertex, first(g), first(e), sign)

# The larger witness. Compare its precursor with independent integer ghosts
# through the last required degree of x and of y^24.
v = "1111221210211022"
k, h = 162, 726
a, b = arc["ghost_reader"](39*k+h//3)(v)
d, alpha = first(a)
e, beta = first(b)
assert (d, e) == (39*k, 36*k)
x = [(r+s)*beta % 3 for r,s in zip(a[e:e+h+1], b[e:e+h+1])]
y = [r*alpha % 3 for r in a[d:d+h//3+1]]
assert len(x) == h+1 and len(y) == h//3+1
q = power(y, 8, 3)
j, c = first([r - (q[i//3] if i%3 == 0 else 0)
              for i,r in enumerate(power(x, 26, 3))])
print(v, d, e, j, c)
assert (j, c) == (726, -1)
