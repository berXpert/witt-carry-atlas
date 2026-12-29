"""Exact sign-query classification with both prescribed radical vectors."""
from collections import Counter, defaultdict
from itertools import combinations, product

if not __debug__:
    raise RuntimeError("assertions required")

vertices = tuple(range(6))
edges = tuple(combinations(vertices, 2))
local_edges = tuple(combinations(range(4), 2))
labels = ("success", "failure", "one", "two")


def rank(rows):
    rows = [list(row) for row in rows]
    d = 0
    for j in vertices:
        pivot = next((i for i in range(d, 6) if rows[i][j]), None)
        if pivot is None:
            continue
        rows[d], rows[pivot] = rows[pivot], rows[d]
        for i in range(d+1, 6):
            c = rows[i][j]*rows[d][j]  # inverse equals itself for a nonzero trit
            rows[i] = [(x-c*y) % 3 for x, y in zip(rows[i], rows[d])]
        d += 1
    return d


def quotient(a, b):
    # Images of e_0,...,e_5 in the basis omitting 0 and a.
    basis = tuple(i for i in vertices if i not in (0, a))
    Q = [[int(i == j) for j in basis] for i in vertices]
    for side in (range(a), range(a, a+b)):
        Q[side[0]] = [-int(j in side) for j in basis]
    return Q


def lift(Q, t):
    R = [[0]*6 for _ in vertices]
    for i, j in edges:
        val = sum(v*(Q[i][x]*Q[j][y]-Q[i][y]*Q[j][x])
                  for v, (x,y) in zip(t, local_edges))
        R[i][j], R[j][i] = val % 3, -val % 3
    return R


def terms(R, quartet):
    i,j,k,l = quartet
    return tuple(x % 3 for x in (R[i][j]*R[k][l], -R[i][k]*R[j][l], R[i][l]*R[j][k]))


def decision(graph, a, b):
    """Support-only decision tree on realizable inputs."""
    g = dict(zip(edges, graph))
    for C in combinations(vertices,5):
        if all(g[e] for e in combinations(C,2)):
            return "success"
    for i,j,k,l in combinations(vertices,4):
        if g[i,j]*g[k,l] + g[i,k]*g[j,l] + g[i,l]*g[j,k] == 1:
            return "success"

    A, B = set(range(a)), set(range(a,a+b))
    keep = set(vertices)
    large = []
    for side in (A,B):
        if len(side) <= 2:
            keep.remove(min(side))
        else:
            large.append(side)
    missing = [e for e in edges if set(e) <= keep and not g[e]]
    touched = set().union(*missing)
    if len(touched) != 2*len(missing):
        return "failure"
    n = len(missing)
    if not large:
        return "one" if n else "two"
    if len(large) == 2:
        if n in (2,3) and all(len(A.intersection(e)) == 1 for e in missing):
            return "one"
    elif n in (1,2):
        S = large[0]
        if len(S) == 3 and all(len(S.intersection(e)) == 1 for e in missing):
            return "one"
        if len(S) == 4 and touched <= S:
            return "one"
    return "failure"


def classify(a, b):
    assert min(a,b) >= 1 and a+b <= 6
    A, B = range(a), range(a, a+b)
    Q = quotient(a,b)
    quartets = [tuple(i for i in vertices if i not in (u,v)) for u,v in product(A,B)]
    groups = defaultdict(list)
    for t in product(range(3), repeat=6):
        R = lift(Q,t)
        assert all(sum(R[i][j] for i in side)%3 == 0 for side in (A,B) for j in vertices)
        assert tuple(R[i][j] for i,j in combinations(quartets[0],2)) == t
        d = rank(R)
        assert d in (0,2,4)
        for S in quartets:
            assert bool(sum(terms(R,S))%3) == (d == 4)
        graph = tuple(bool(R[i][j]) for i,j in edges)
        groups[graph].append((R,d == 4))

    result = {}
    for graph, rows in groups.items():
        R = rows[0][0]
        outcomes = {good for _,good in rows}
        h = {S:sum(map(bool, terms(R,S))) for S in combinations(vertices,4)}
        clique = any(all(R[i][j] for i,j in combinations(C,2))
                     for C in combinations(vertices,5))
        assert all(S in quartets for S in h if h[S] == 1)
        assert (outcomes == {True}) == (1 in h.values() or clique)
        if len(outcomes) == 1:
            result[graph] = "success" if True in outcomes else "failure"
            continue
        assert all(h[S] in (2,3) for S in quartets)
        S = min(quartets, key=h.get)
        if h[S] == 2:
            for M,good in rows:
                x,y = filter(bool, terms(M,S))
                assert (x == y) == good
            result[graph] = "one"
        else:
            assert max(a,b) <= 2
            assert len(rows) == 64
            for M,good in rows:
                x,y,z = terms(M,S)
                assert (x != y or x != z) == good
            # No one four-cycle comparison, even on an ineligible quartet.
            for T in h:
                for i,j in combinations(range(3),2):
                    if not (terms(R,T)[i] and terms(R,T)[j]):
                        continue
                    responses = {(terms(M,T)[i] == terms(M,T)[j],good) for M,good in rows}
                    assert any((r,True) in responses and (r,False) in responses
                               for r in (True,False))
            result[graph] = "two"
    assert all(decision(g,a,b) == label for g,label in result.items())
    return result


if __name__ == "__main__":
    print("a b", *labels)
    totals = Counter()
    for a in range(1,6):
        for b in range(1,7-a):
            c = Counter(classify(a,b).values())
            print(a,b,*(c[k] for k in labels))
            totals.update(c)
    print("total",*(totals[k] for k in labels))
    print("forms",15*3**6)
