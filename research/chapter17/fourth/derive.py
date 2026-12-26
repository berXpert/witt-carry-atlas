"""Recover the four singleton differences from the six-digit carry."""
from pathlib import Path
import sys

chapter = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(chapter/'suffix4'))
from check import add, beta, cube, identity, mult, multiply, power, routes, sum_terms

K = 26865
I = 26244


def ghost(word, limit):
    """Integer ghost recursion through two rows past the given word."""
    def cube_row(f, mod):
        out = [0]*limit
        for i, x in enumerate(f):
            if x:
                for j, y in enumerate(f[:limit-i]):
                    out[i+j] += x*y
        square = [x%mod for x in out]
        out = [0]*limit
        for i, x in enumerate(square):
            if x:
                for j, y in enumerate(f[:limit-i]):
                    out[i+j] += x*y
        return [x%mod for x in out]

    def child(state, digit):
        y = [digit]+state[0][1:]
        out = []
        for j, f in enumerate(state[1:], 1):
            mod = 3**(j+1)
            y = cube_row(y, mod)
            z = [(a-b)%mod for a, b in zip(f, y)]
            z[0] = 0
            assert all(x%3 == 0 for x in z)
            out.append([x//3 for x in z])
        return out

    state = []
    y = [1, 1]+[0]*(limit-2)
    for i in range(1, len(word)+3):
        mod = 3**(i+1)
        y = cube_row(y, mod)
        state.append([0]+[(-x)%mod//3 if j<3**i else 0 for j,x in enumerate(y[1:],1)])
    for digit in word:
        state = child(state, int(digit))
    a = state[0]
    b = [(x-y)%3 for x,y in zip(child(state,0)[0],a)]
    return tuple({i:x for i,x in enumerate(f) if x} for f in (a,b))


def stretch(n):
    return 3*stretch(n//3) if n and n%3 == 0 else 1


def pullback(word, poly, d):
    """Write the next A,Z in terms of the previous A,Z of weights 4,9."""
    cap = K*4//d
    p,q = map(int, word[-2:])
    a = {(1,0):1}
    x = sum_terms(35, (1,{(2,0):beta(word[:-2])-p,(0,1):1}))
    a3 = cube(a)
    a4 = mult(a3,a,23)
    A = sum_terms(23, (1,a3),(p,a4),(1,mult(a4,a,23)),(-q,mult(x,x,23)))
    B = sum_terms(35, (1,cube(x)),(q,mult(cube(x),x,35)))
    Z = sum_terms(35, (1,B),(-beta(word),mult(A,A,35)))
    assert min(4*i+9*j for i,j in Z) == 27

    def pw(base, n, weight, spare):
        if n == 0:
            return {(0,0):1}
        if n%3 == 0:
            return cube(pw(base,n//3,weight,spare//3))
        return mult(base,pw(base,n-1,weight,spare),weight*n+spare)

    parts = []
    for (i,j),c in poly.items():
        spare = cap-12*i-27*j
        assert spare >= 0
        assert not i or spare < 12*stretch(i)
        assert not j or spare < 9*stretch(j)
        parts.append((c,mult(pw(A,i,12,spare),pw(Z,j,27,spare),cap)))
    return sum_terms(cap,*parts)


def evaluate(poly, A, Z, d, limits):
    a = {i-d:x for i,x in A.items()}
    z = {i-9*d//4:x for i,x in Z.items()}
    assert min(a) == min(z) == 0
    parts = []
    for (i,j),c in poly.items():
        start = (4*i+9*j)*d//4
        n = K-start+1
        assert not i or n <= stretch(i)*(limits[0]-d)
        assert not j or n <= stretch(j)*(limits[1]-9*d//4)
        row = multiply(power(a,i,n),power(z,j,n),n)
        parts.append((c,{start+k:x for k,x in row.items()}))
    return add(K+1,*parts)


def test(w):
    s = 2 if w.startswith('120') else 1
    A,B = ghost(w[:6],96)
    assert beta(w[:6]) == 0 and A[24] == B[54] == s
    assert not any(i in B for i in range(55,66))
    u = {i-24:s*x%3 for i,x in A.items() if i<34}
    assert u == ({0:1,3:1,6:2,8:2} if s==2 else {0:1,8:2,9:2})
    P = identity(beta(w),1)
    P = pullback(w,P,216)
    P = pullback(w[:10],P,72)
    # The length-six seed needs its own ghost comparison.
    actual,second = ghost(w[:8],196)
    assert add(124,(1,actual)) == add(124,(1,power(A,3,124)),
        (int(w[6]),power(A,4,124)), (1,power(A,5,124)),
        (-int(w[7]),power(add(96,(1,B),(-int(w[6]),power(A,2,96))),2,124)),
        (s,{108:1}))
    U = add(124,(1,actual),(-s,{108:1}))
    X = add(96,(1,B),(-int(w[6]),power(A,2,96)))
    assert second == add(196,(1,power(X,3,196)),(int(w[7]),power(X,4,196)))

    def specialize(row):
        Z = add(196,(1,second),(-beta(w[:8]),power(row,2,196)))
        return evaluate(P,row,Z,72,(124,196))

    exact = specialize(actual)
    base = specialize(U)
    assert add(K+1,(1,exact),(-1,base)) == {I+486:1}
    Q = pullback(w[:8],P,24)
    expected = {(0,486):-1,(729,162):s,(864,108):-1,(1107,0):s,
                (567,243):-1,(810,135):-s,(1053,27):1,(1116,0):-1,
                (855,117):-1,(1098,9):-s,(876,108):-1,(1119,0):s}
    assert Q == {key:v%3 for key,v in expected.items()}
    assert base == evaluate(Q,A,B,24,(96,96))
    result = add(K+1,(1,{26784+54:1}),(-1,{26784+9*i:x for i,x in u.items()}))
    assert result == exact
    x,y = routes[beta(w)][1]
    print(w+x,w+y,sorted(result.items()))
    return w+x,w+y


if __name__ == '__main__':
    pairs = {test(t.replace('?',j)) for t in ('12011?212211','21022?121122') for j in '12'}
    expected = set()
    for line in (chapter/'holdout/pairs.txt').read_text().splitlines():
        x,y,keys = line.split()
        if ',' not in keys:
            expected.add((x,y))
    assert pairs == expected
