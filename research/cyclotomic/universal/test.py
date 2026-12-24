"""Predict the nonpivot signed coordinate without its digits. Python 3.10+."""
import json
import re
import sys
from collections import Counter
from fractions import Fraction as Q
from math import comb
from pathlib import Path

here = Path(__file__).resolve().parent
cyclo, signed = here.parent, here.parents[1] / "signed"
sys.path[:0] = [str(signed / "unit-tests"), str(signed / "atlas"), str(cyclo)]
from heights import read, regulator, height, h
from audit import kernel, solve, path
from astra.carry import recover, extend
from vela.symbols import divide, moment

M = 729


def val(a):
    return next((i for i in range(6) if a % (3**(i+1))), 6)


def predict(pivot, x, y, digits):
    """x is primitive. Lift b one trit at a time using ay-bx."""
    b, m, carry = 0, 1, 0
    a = u = v = 0
    for _ in range(digits):
        i, k, l = (z//m % 3 for z in (pivot, x, y))
        # At the first step the quadratic term is essential (m=1).
        j = (carry+i*v+a*l-b*k+m*i*l)*pow(u+m*k, -1, 3) % 3
        carry, rem = divmod(carry+i*v+a*l-j*u-b*k+m*(i*l-j*k), 3)
        assert rem == 0
        a, b, u, v, m = a+m*i, b+m*j, u+m*k, v+m*l, m*3
        assert a*v-b*u == carry*m
    return b


def test(d, r, R, A, factor):
    s = min(map(val, R))
    assert s < 6
    g = 3**s
    p = next(i for i in (0,1) if val(R[i]) == s)
    x, y = R[p]//g, R[1-p]//g
    assert A[p] % g == 0
    a = A[p]//g
    b = predict(a, x, y, 6-s)
    # Reveal the target only after all its trits were produced.
    assert g*b == A[1-p] and min(map(val, A)) == s
    unit = a*pow(x,-1,M//g) % (M//g)
    assert (8*unit-factor) % (M//g) == 0
    # Invert the cyclotomic generator on both leading vectors.
    sign = (-1)**r
    assert predict(sign*a, sign*x, sign*y, 6-s) == sign*b % (M//g)
    # Wrong local sign on A^- only. Measure the primitive determinant.
    wrong = val(2*a*y)
    assert wrong == min(val(a*y+b*x),6)
    return s, p, wrong if wrong < 6-s else None


def arithmetic(d, points):
    if not points:
        return [2,2]
    if len(points) == 2:
        return regulator(d,*points)
    h.A = -d*d
    z,B = height(points[0])
    assert z%3 == B%3 == 0
    i = (9**3-1)//4
    j = 3*i+1
    c = h.residue(Q(comb(2*i,i),comb(2*j,j)))*pow(d*d*pow(4,-1,M),i-j,M) % M
    x,y = B//3,-(z//3)**2*pow(c,-1,M)
    return [t*pow(h.log_unit(Q(4))//3,-1,M)%M for t in (2*x+6*y,2*x-2*y)]


def layers(table, d, r):
    D, weights = kernel(d)
    scale = 2 if D == d else 4
    old = {}
    central = sum(s*sum(table[i] for i in path(u,D)) for u,s in weights)
    assert (central == 0) == (r > 0)
    N = (32 if d%2 else 16)*d*d
    for n in range(1,5):
        m = 3**(n+1)
        row = [sum(s*sum(table[i] for i in path(a*D+u*m,m*D)) for u,s in weights)
               for a in (pow(4,j,m) for j in range(3**n))]
        k = next(j for j in range(len(row)) if N*pow(4,j,m)%m in (1,m-1))
        assert all(z == (-1)**r*row[(k-j)%len(row)] for j,z in enumerate(row))

        def extract(values,inverse):
            for i in range(n-1,0,-2):
                values = divide(values,i)
            values = [(-1)**(1+n//2)*v for v in values]
            jet = [Q(moment(values,k),scale) for k in range(r+1)]
            levels = range(n,0,-2)
            z = recover(levels,r,jet)
            if n > 2:
                prev,initial = old[inverse,n-2]
                diff = [a-b for a,b in zip(values,prev)] + values[len(prev):]
                for i in levels[1:]:
                    diff = divide(diff,i)
                delta = [Q(moment(diff,k),scale) for k in range(r+1)]
                digit,result = extend(levels[1:],n,r,initial,delta)
                assert result == z and digit == z//3
            old[inverse,n] = values,jet
            return z
        z = extract(row,False)
        mod = 3**((n+1)//2)
        assert extract(row[:1]+row[:0:-1],True) == (-1)**r*z % mod
        yield n, z, mod


def main():
    table = solve()
    records = (here / "fresh.txt").read_text().splitlines()
    assert len(records) == 12
    for idx,(raw,target) in enumerate(zip(records[:6],records[6:])):
        data,coords = raw.split("], [",1)
        d,r,c,R = json.loads(data+"]]")
        assert d == (2,19,13,14,2113,2201)[idx] and r == idx//2
        coords = re.sub(r"-?\d+(?:/\d+)?", r'"\g<0>"', "["+coords[:-1])
        points = [tuple(map(Q,p)) for p in json.loads(coords)]
        assert len(points) == r and arithmetic(d,points) == R
        # Arithmetic-only prediction using the unadjusted local prefactor.
        guess = [c*z*pow(8,-1,M) % M for z in R]
        label,A = json.loads(target)
        assert label == d and A == guess
        result = test(d,r,R,A,c)
        rows = []
        for n,z,mod in layers(table,d,r):
            assert z == A[1-n%2] % mod
            rows.append(z)
        print("fresh",d,"rank",r,"R",R,"A",A,"layers",rows,"test",result)

    for line in (cyclo / "rankcontrols/pari.jsonl").read_text().splitlines():
        d,r,_,_,_,c,_,H,A,_ = json.loads(line)
        R = [z % M for z in H[-1]] if r else [2,2]
        A = [z % M for z in A]
        assert (all((8*z-c*w)%M==0 for z,w in zip(A,R))) == (d!=82)
        print("control",d,"test",test(d,r,R,A,c*(4 if d==82 else 1)))

    counts, failures, delays = Counter(), Counter(), []
    for source in ("quartic","unit-tests"):
        for row,points in read(signed / source / "replay.txt"):
            d,k = row[:2]
            R = regulator(d,*points)
            P,Q0 = points
            assert regulator(d,Q0,P) == R == row[4]
            assert regulator(d,P,(Q0[0],-Q0[1])) == R
            s,p,w = test(d,2,R,row[3],8*k*(4 if d==1513 else 1))
            counts[s,p] += 1
            failures[w] += 1
            if w is not None and w >= 3:
                print("late wrong sign",d,"A",row[3],"R",R,"valuation",w)
            if s:
                delays.append((d,s,p,w))
    assert sum(counts.values()) == 74 and len(delays) == 9
    assert failures == {0:37,1:27,2:7,3:1,4:2}
    print("rank two (content, pivot) counts",sorted(counts.items()))
    print("wrong sign valuation counts",sorted(failures.items(),key=lambda t:str(t[0])))
    print("double delays",delays)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    main()
