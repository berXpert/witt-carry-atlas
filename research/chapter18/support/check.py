"""Sparse pair recursion in the slot order m, m/3, ..., 1."""
from collections import Counter
from itertools import product
from pathlib import Path
from runpy import run_path

ROOT = Path(__file__).resolve().parents[1]


def step(A,B,a,b):
    x = A[0]
    Y = [(B[0]-a)%3] + [(r+a*x*t)%3 for t,r in zip(A[1:], B[1:])]
    z = Y[0]
    tail = [(t+a*x*l+b*z*r)%3 for t,l,r in zip(A[1:]+(0,), A,Y)]
    tail[0] = (tail[0]+b*z*z)%3
    return (x,*tail), (*Y,0)


def read(A,B):
    s = B[0]
    assert s
    G = [s*t%3 for t in A]
    F = [0]+[(s*r+A[0]*t)%3 for t,r in zip(A[1:],B[1:])]
    return G,F


def first(A,B):
    G,F = read(A,B)
    return next((i for i,(g,f,h) in enumerate(zip(G,F,F[1:]+[0]))
                 if (g+G[0]*f+h)%3),None)


def histories(level):
    for digits in product([1,2], repeat=2*level+1):
        A,B = (3-digits[0],), (digits[0],)
        for a,b in zip(digits[1::2],digits[2::2]):
            A,B = step(A,B,a,b)
        yield ''.join(map(str,digits)),A,B


def scan(level):
    spec = Counter()
    paths = {}
    quiet = []
    clash = None
    for w,A,B in histories(level):
        if not B[0]:
            continue
        i = first(A,B)
        spec[i] += 1
        if i is None:
            quiet.append((w,A,B))
        prev = paths.setdefault((A,B),w)
        if prev[-1] != w[-1] and not clash:
            clash = prev,w
    counts = [spec[i] for i in range(level+1)]
    print(level,sum(spec.values()),len(paths),counts,len(quiet),clash,flush=True)
    return quiet


def verify_graph():
    graph,parents,_ = run_path(str(ROOT/'spectra/audit.py'))['load']()
    for j in (3,4):
        live = ({i for i,r in enumerate(graph) if r[:2] == (54,108)}
                if j == 3 else {709})
        for _ in range(2*j - int(j == 4)):
            assert all(graph[p][2] != i for i in live for p in parents[i])
            live = set().union(*(parents[i] for i in live))
        assert all(graph[i][:2] == (2,4) for i in live)
        starts = set().union(*(parents[i] for i in live))
        assert all(graph[p][2] not in live for p in starts)
        assert 0 in starts and all(graph[p][0] == 1 for p in starts)
        assert all(graph[q][2] == p and q in starts and
                   graph[q][3] != p and graph[q][4] != p
                   for p in starts if p != 0 for q in parents[p])
        print('seed vertices',j,sorted(live),'zero-prefix vertices',len(starts))


def verify_ghost(quiet):
    arc = run_path(str(ROOT/'arcs/check.py'))
    power = arc['power']
    pair = arc['ghost_reader'](5)
    for w in ['1','2','01','02','001','002']:
        A,B = pair(w)
        c = int(w[-1])
        assert A[:3] == [0,0,3-c] and B[:5] == [0,0,0,0,c]
    m = 729
    for w,A,B in quiet:
        a,b = arc['ghost_reader'](5*m+27)(w)
        for coeff,row,end in [(A,a,3*m),(B,b,5*m)]:
            assert {i:x for i,x in enumerate(row[:end]) if x} == {
                end-m//3**i:x for i,x in enumerate(coeff) if x}
        s = B[0]
        g = [s*x%3 for x in a[2*m:3*m+28]]
        # E/t^(4m), computed from the original responses.
        e = [(s*x-y)%3 for x,y in zip(b[4*m:],power(g,2,3))]
        h = power(g,7,3)
        p = power(g,5,3)
        for i in range(len(h)):
            cube = e[(2*m+i)//3] if (2*m+i)%3 == 0 else 0
            h[i] = (h[i]+cube+sum(x*y for x,y in zip(p,e[i::-1])))%3
        assert not any(h[:-1]) and h[-1]
        print('ghost',w,'trigger',s,'H',14*m+len(h)-1,h[-1],flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    verify_graph()
    print('j ties profiles slot-counts silent first-clash')
    results = {j: scan(j) for j in range(3,9)}
    assert len(results[6]) == 4
    verify_ghost(results[6])
