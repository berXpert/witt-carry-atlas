"""Count labelled reverse paths, then test terminal coefficients and repetition."""
from collections import Counter
from itertools import product
import sys

sys.path.insert(0, '../blocks')
from predict import flip, project, quiet, row_back, slots
from insertion import run

if not __debug__:
    raise RuntimeError("enable assertions")

pairs = tuple(product((1, 2), repeat=2))
ends = [f'1{i}211{j}121222' for i, j in pairs]


def back(state, pair):
    z, loss, u, v = state
    a, b = pair
    U, V = row_back(dict(enumerate(u)), dict(enumerate(v)), a, b, z, 2)
    gain = min(U.keys() | V.keys())
    assert gain == int(u[0] == 0)
    cost = loss+1-gain
    if cost > 2:
        return None
    assert max(U.keys() | V.keys())-gain <= 1+cost
    def strip(row):
        return tuple(row.get(i+gain, 0) for i in range(4))
    return ((z+a)%3, cost, strip(U), strip(V))


def accept(state):
    z, loss, u, v = state
    return z == 1 and u[0] == 0 and u[1] == v[0] and (u[2]+v[2]-u[3])%3 == 0


def pull(state, w):
    for a, b in reversed(list(zip(w[::2], w[1::2]))):
        state = back(state, (int(a), int(b)))
        assert state
    return state


def graph():
    start = [(s, 0, (1,s,0,0), (s,2,0,0)) for s in (1,2)]
    rows = [Counter(start)]
    for n in range(11):
        current = rows[n]
        count = sum(k for s,k in current.items() if accept(s))
        print('pairs, states, paths, accepted', n, len(current), sum(current.values()), count)
        assert count == (4 if n >= 6 else 0)
        out = Counter()
        for s,k in current.items():
            for pair in pairs:
                t = back(s, pair)
                if t:
                    out[t] += k
        rows.append(out)
    assert rows[8] == rows[10]
    for tail in ends:
        for w in (tail, '22'+flip(tail)):
            winners = [s for s in start if s[0] == (1-sum(map(int,w[::2])))%3]
            assert len(winners) == 1
            s = pull(winners[0], w)
            assert accept(s) and s[1] == 2 and pull(s, '2211') == s


def coefficients():
    for seed in ('122211211', '211112122'):
        for k in range(4):
            n = 81*3**k
            result = []
            for tail in ends:
                w = '2211'*(k//2) + ('22'+flip(tail) if k%2 else tail)
                word = seed + (flip(w) if seed[0] == '2' else w)
                assert quiet(*slots(word))
                L = project(word)[2]
                i = min(L)
                assert i%n == 0
                result.append((i//n,L[i]))
            assert result == [(27,1),(51,1),(27,2),(27,1)]
            print('seed, k, normalized hits', seed, k, result)


def delta(A, B, tail):
    x = A[0]
    K = ({1:1,2:-x,3:1},{0:1,3:x})
    C = ({0:-x,1:2},{0:2,1:x})
    block,R,S,U,V,J = run(A,B,'2211',9,*K)
    assert U == {3:1,4:3-x,5:1} and V == {2:1,5:x} and not J
    assert R[0] == x and S[0] == 1
    def suffix(P,Q):
        d,_,q,u,v,j = run(P,Q,tail,81,*C)
        assert q[0] == 2 and u == {5:1,6:3-x,7:1} and v == {4:1,7:x}
        assert j == {81:2,243:x,729:1}
        return d
    old,new = suffix(A,B),suffix(R,S)
    return tuple((i+j-k)%3 for i,j,k in zip(block,new,old))


def repeat():
    for tail in ends:
        counts = Counter()
        for x in (1,2):
            for terms in product(range(3),repeat=5):
                a,b = [0]+list(terms),[0]
                for i,h in enumerate([1,-x,1,0,0],1):
                    b.append(x*(h-a[i]+x*a[i-1]-(a[i-2] if i>=3 else 0)
                                -(b[i-3] if i>=4 else 0))%3)
                d = delta([x]+a[1:],[1]+b[1:],tail)
                counts[d if tail == ends[1] else d[:2]] += 1
        expected = (0,0,0,0,2) if tail == ends[1] else (0,0)
        assert counts == {expected:486}
        print('correction', tail, expected, counts[expected])


graph()
coefficients()
repeat()
