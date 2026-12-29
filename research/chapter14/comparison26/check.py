"""Joint score, maximal six-vertex support test and archived arithmetic panels."""
from ast import literal_eval
from collections import Counter, defaultdict
from itertools import combinations, product
from math import comb
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("enable assertions")

here = Path(__file__).resolve().parent
V = tuple(range(6))
edges = tuple(combinations(V, 2))
fours = tuple(combinations(V, 4))
cliques = [tuple(combinations(five, 2)) for five in combinations(V, 5)]


def entries(M, subset):
    return tuple(M[i][j] for i, j in combinations(subset, 2))


def score(t):
    a, b, c, d, e, f = t
    pairs = [(a, f), (b, e), (c, d)]
    h = sum(bool(x*y) for x,y in pairs)
    s = sum(map(bool, t))
    ok = (a*f-b*e+c*d) % 3 != 0
    W = -9+4*s-comb(s,2)+3*h-2*h*(s-2)+comb(s,4)
    assert W == (h==1)-9*(s==0)-5*(s==1)-2*(s==2 and h==0)
    assert W <= (h==1) <= ok
    return W, h==1, ok


def test(M):
    # Edge data only.
    unique = any(score(entries(M, S))[1] for S in fours)
    five = any(all(M[i][j] for i,j in C) for C in cliques)
    return unique, five


def kills(M, vec):
    return all(sum(M[i][j]*vec[j] for j in V) % 3 == 0 for i in V)


def exhaustive():
    # Permute and rescale each section so its active coordinates form a block
    # of ones. Inactive coordinates play no role in the radical constraints.
    count = 0
    for a in range(1,6):
        for b in range(1,7-a):
            A, B = range(a), range(a,a+b)
            keep = [i for i in V if i not in (0,a)]
            by_graph = defaultdict(set)
            totals = Counter()
            for t in product(range(3), repeat=6):
                M = [[0]*6 for _ in V]
                for (x,y),v in zip(combinations(keep,2), t):
                    M[x][y], M[y][x] = v, (-v)%3
                for side in (A, B):
                    x = side[0]
                    for y in V:
                        if x != y:
                            v = sum(M[i][y] for i in side[1:])
                            M[x][y], M[y][x] = (-v)%3, v%3
                for side in (A, B):
                    assert kills(M, [int(i in side) for i in V])
                _, single, ok = score(t)
                any_single, five = test(M)
                assert single <= any_single <= ok and five <= ok
                assert any_single == any(score(entries(M,[i for i in V if i not in (u,v)]))[1]
                                         for u,v in product(A,B))
                graph = tuple(bool(M[x][y]) for x,y in edges)
                by_graph[graph].add(ok)
                totals.update(dict(single=single, any=any_single, certified=any_single or five, ok=ok))
                count += 1
            for graph, results in by_graph.items():
                M = [[False]*6 for _ in V]
                for (i,j), x in zip(edges,graph):
                    M[i][j] = x
                assert any(test(M)) == (results == {True})
            if a+b == 6:
                print("model",a,b,*totals.values())
    assert count == 10935
    print("checked forms",count)


def rows(path):
    for line in path.read_text().splitlines():
        yield literal_eval(line)


def panel(id):
    src = here.parent / f"family{id}"
    four = here.parent / "family24" if id==23 else src
    Ts = {tuple(r[1:4]):r[-1] for r in rows(four / "entries.txt") if r[0]==id}
    six = here if id<=25 else src
    Ms = {tuple(r[1:4]):r[-1] for r in rows(six / "support.txt") if r[0]==id}
    C = Counter()
    for row in rows(src / "panel.txt"):
        if len(row)!=14:
            continue
        C["scored"] += 1
        a,b,k,d,z,P,e,Q,f = row[5:]
        ex = [v for p,v in zip(P+Q,e+f) if p not in row[3]]
        m = sum(ex)
        h = sum(v-1 for v in ex)
        assert k==a+b-2==m-h-2
        if k!=4:
            continue
        C["order4"] += 1
        key = tuple(row[:3])
        T, M = Ts.pop(key), Ms.pop(key)
        assert all((M[i][j]+M[j][i])%3==0 for i,j in product(V,repeat=2))
        A,B = [[i for i in side if ex[i]%3] for side in (range(a),range(a,6))]
        for side in A,B:
            assert any(kills(M, [dict(zip(side,v)).get(i,0) for i in V])
                       for v in product((1,2), repeat=len(side)))
        keep = [i for i in V if i not in (A[0],B[0])]
        assert list(map(bool,T))==list(map(bool,entries(M,keep)))
        W,single,ok = score(T)
        assert ok==(d==0)
        any_single,five = test(M)
        scores = [score(entries(M,[i for i in V if i not in (u,v)])) for u,v in product(A,B)]
        assert all(r[2]==ok for r in scores)
        assert any(r[1] for r in scores)==any_single
        assert single<=any_single<=ok and five<=ok
        C.update(dict(repeat=h>0, W=W, single=single, any=any_single,
                      extra=five and not any_single, certified=any_single or five, ok=ok))
    assert not Ts and not Ms
    print(id, *(C[s] for s in "scored order4 repeat W single any extra certified ok".split()))


if __name__=="__main__":
    if len(sys.argv)==1:
        exhaustive()
    print("id scored order4 repeat W single any extra certified ok")
    for i in list(map(int,sys.argv[1:])) or (23,24,25):
        panel(i)
