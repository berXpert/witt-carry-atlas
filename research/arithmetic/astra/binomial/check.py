"""Finite tests of the binomial excess note using the Atlas GMP ghost driver."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")


def trit(i):
    return 1 if i == 1 else -1


def read(words):
    request = "".join(f"{w or '-'} {k} 2\n" for w, k in words.items())
    lines = check_output([sys.argv[1]], input=request, text=True).splitlines()
    assert len(lines) == len(words)
    rows = {}
    for (w, k), line in zip(words.items(), lines):
        a, b = (bytes(int(c) for c in s) for s in line.split())
        assert len(a) == len(b) == k + 1
        rows[w] = (a, b)
    return rows


def lead(x):
    d = next(i for i, v in enumerate(x) if v)
    return d, trit(x[d])


def data(pair):
    (d, u), (e, v) = map(lead, pair)
    return d, e, u, v


def mul(x, y):
    n = len(x)
    z = [0] * n
    for i, u in enumerate(x):
        if u:
            for j, v in enumerate(y[:n-i]):
                z[i+j] += u*v
    return [a % 3 for a in z]


def power(x, k):
    y = [1] + [0]*(len(x)-1)
    while k:
        if k % 2:
            y = mul(y, x)
        x = mul(x, x)
        k //= 2
    return y


def excess(pair, cap, factor=1):
    d, e, u, v = data(pair)
    g = gcd(d, e)
    a, b = factor*e//g, factor*d//g
    assert max(d, e) + cap < len(pair[0])
    x = power(pair[0][d:d+cap+1], a)
    y = power(pair[1][e:e+cap+1], b)
    lam = v**b*u**a
    return next((i for i in range(cap+1) if (y[i]-lam*x[i]) % 3), None)


def S(i):
    return "011" if i == 1 else "022"


def census():
    words = {"".join(p): 256 for k in range(7) for p in product("012", repeat=k)}
    rows = read(words)
    A, B = rows[""]
    assert [(i,c) for i,c in enumerate(A) if c] == [(1,2),(2,2)]
    assert list(B) == [(-c) % 3 for c in power(A, 4)]
    seeds = []
    hits = 0
    for w, pair in rows.items():
        d,e,u,v = data(pair)
        if not w:
            continue
        assert max(d,e) + 96 <= 256
        j = excess(pair, 32)
        assert j is not None and j > 0, (w,d,e)
        assert excess(pair, 96, 3) == 3*j
        assert excess(pair, 32, 2) == j
        if w[-1] != "0" and d < e < 2*d:
            seeds.append(w)
        hits += 1
    print("lengths 0..6, inclusive cap 256, empty identity and", hits, "nonempty power tests")
    for w in ("121","122","10220011","10220022"):
        pair = rows[w] if w in rows else read({w: 100})[w]
        print(w, data(pair), "J", excess(pair, 15))
    jobs, tests = {}, []
    for w in seeds:
        d,e,u,v = data(rows[w])
        j = excess(rows[w],32)
        for i,c in product((1,-1),repeat=2):
            z = w + S(i) + S(c)
            # Check the entire predicted relative window.
            h = min(9*(e-d), 6*(2*d-e))
            jobs[z] = 18*e+h
            tests.append((z,d,e,i,c,j,h))
    out = read(jobs)
    exact = 0
    for z,d,e,i,c,j,h in tests:
        assert data(out[z]) == (18*d,18*e,-i,-c), z
        for src, dst, r, sign in zip(rows[z[:-6]],out[z],(d,e),(-i,-c)):
            width = (h+8)//9
            expected = power(src[r:r+width],2)
            assert len(expected) == width
            assert all(dst[18*r+k] == (0 if k%9 else (sign*expected[k//9])%3)
                       for k in range(h)), (z,r)
        got = excess(out[z],h)
        if 9*j < h:
            assert got == 9*j, (z,got,j,h)
            exact += 1
        else:
            assert got is None or got >= h
    print("double repeats on",len(seeds),"stems,",len(tests),"tests,",exact,
          "strict predictions, maximum inclusive cap",max(jobs.values()))


def families():
    jobs, predicted = {}, {}

    def check(w,d,e,u,v,gap):
        jobs[w] = max(jobs.get(w,0),max(d,e)+gap)
        predicted[w] = (d,e,u,v,gap)

    for n in range(4):
        # Start with a positive trigger. Decline it, then append 1, at each step.
        w = "1"
        beta = 1
        for _ in range(n):
            w += ("2" if beta == 1 else "1") + "1"
            beta = -beta
        gap = max(1,2*3**n//3)
        d = 2*3**n
        check(w,d,2*d,-1,beta,gap)
        # From a tie, 011 or 022 with matching digit produces ratio one.
        y = w + S(beta)
        check(y,6*d,6*d,beta,-beta,gap)
        for c in "12":
            check(y+c,6*d,18*d,-beta,beta,gap)
        # Declining the trigger gives 3/2. S twice frees both signs.
        h = w + ("2" if beta == 1 else "1")
        check(h,2*d,3*d,-beta,-1,gap)
        z = h+"0111"
        check(z,12*d,27*d,-1,-1,gap)
        for i in (1,-1):
            check(z+S(i),72*d,72*d,-i,-i,gap)
        for g in range(4):
            check(w+"0"*(1+g),d,(3+2*g)*d,-1,(-1)**(g+1),gap)
            check(h+"0"*(2+g),2*d,(9+4*g)*d,-beta,(-1)**(g+1),gap)
        check(h+"01100",9*d,36*d,-1,-1,gap)
    for w in ["11","11011","10220011","1101"]:
        d,e,u,v = data(read({w: 128})[w])
        for i,c in product((1,-1),repeat=2):
            z = w + S(i) + S(c)
            for g in range(4):
                if 3*e < 5*d or (3*e == 5*d and i != c):
                    check(z+"0"*(g+2),18*d,18*(3*e+2*g*d),-i,(-1)**g*(-c if 3*e<5*d else -i),9)
    out = read(jobs)
    for w,(d,e,u,v,gap) in predicted.items():
        assert data(out[w]) == (d,e,u,v), (w,data(out[w]),predicted[w])
        for x,k in zip(out[w],(d,e)):
            assert not any(x[k+1:k+gap]), (w,k,gap)
    print("endpoint, finish and tail tests",len(out),"maximum inclusive cap",max(jobs.values()))


def example():
    jobs = {"10220011"+"011011"*n:72*18**n+9**n for n in range(3)}
    for n,(w,pair) in enumerate(read(jobs).items()):
        d,e,u,v = data(pair)
        j = excess(pair,9**n)
        assert (d,e,u,v,j)==(63*18**n,72*18**n,-1,-1,9**n)
        print(w, F(e,d), d,e,"J",j,"order",8*d+j,"inclusive cap",jobs[w])


if __name__ == "__main__":
    census()
    families()
    example()
