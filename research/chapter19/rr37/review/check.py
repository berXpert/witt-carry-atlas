"""RR37. Direct graded check of the non-geometric slope reversal."""
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B check.py directory-of-cuts')
root = Path(__file__).resolve().parents[2]
ops = run_path(str(root/'rr28/ops.py'))
load, chart, filtration, insert, pack, mul, plus = (
    ops[k] for k in ('load','small_chart','filtration','insert','pack','multiply','plus'))
R = load(Path(sys.argv[1])/'45.txt',708)
O,E,M = ([p for p in R if chart(p)==t] for t in 'OEM')
layouts = (root/'rr29/review/shifted.txt').read_text().splitlines()
small = [[(E+M)[int(i)] for i in line.split()] for line in layouts]


def sites(A,C):
    sites = sorted(small[0]+[p for p in O if p[0]*p[26]%3==1 or (
        p[11]==p[17]==0 and (p[20]==A*p[0]%3 or
                              (p[20]==C*p[0]%3 and p[14]==0)))])
    assert len(sites)==len(set(sites))==184
    return sites


def change(p):
    # X=U[-27], S=V[-27] vanish on the grid. Add E=-X-S.
    # Substitute from a negative slope presentation into a positive one.
    q = list(p)
    e = -p[4]-p[25]
    for j in (0,2,4,21,24,25):
        q[j] += e
    q[22] -= e
    q[14] += e
    q[35] -= e
    q[20] += p[4]
    q[41] -= p[4]
    return tuple(a%3 for a in q)


def columns(points):
    return [((1<<184)-1,0)]+[pack(col) for col in zip(*reversed(points))]


def generators(points,transport=False):
    cols = columns(points)
    x,w,s,t = [cols[k+1] for k in (0,26,21,20)]
    a,b,c,d,e,f = [mul(y,r) for y in (t,mul(t,t)) for r in (x,w,s)]
    if transport:
        return [c,b[::-1],a,plus(d,f[::-1]),plus(d,e),d]
    return [a,b,c,d,e,f]


def join(x,y):
    return (x[0]<<184 | y[0], x[1]<<184 | y[1])


def step(C,D,pairs):
    # Direct sum of the ordinary readings. The rank increment is
    # the dimension of the span of the paired classes.
    F = {k+184:(a<<184,b<<184) for k,(a,b) in C.items()}
    F.update(D)
    left,right = C.copy(),D.copy()
    basis = []
    for x,y in pairs:
        insert(left,x)
        insert(right,y)
        if insert(F,join(x,y)):
            basis.append((x,y))
    assert len(basis)==len(left)-len(C)==len(right)-len(D)
    return basis


axes = [tuple(int(i==j) for i in range(42)) for j in range(42)]
assert all(change(p)==p for j,p in enumerate(axes) if j not in (4,25))
assert all(change(p)[4]==-p[25]%3 and change(p)[25]==-p[4]%3 for p in axes)
for A,C in ((1,0),(0,1)):
    source = sites(-A,-C)
    target = sites(A,C)
    n = sum(p[20]==0 for p in source)
    assert n==sum(p[20]==0 for p in target)
    transformed = [change(p) for p in target]
    variables = list(zip(columns(source),columns(transformed)))
    pairs = zip(generators(source),generators(target,True))
    dims = []
    for d,((c,_),(f,_)) in enumerate(zip(filtration(source,9),filtration(target,9))):
        if not d:
            continue
        basis = step(c,f,pairs)
        dims.append(len(basis))
        pairs = [(mul(x,u),mul(y,v)) for x,y in basis for u,v in variables]
    assert dims==[6,11 if n==66 else 10,16 if n==66 else 15,20,19,12,5,1,0]
    outside = len(set(transformed)-set(source))
    assert outside=={66:12,70:16}[n]
    print(n,'graded graph',dims,'mapped sites outside source',outside)
