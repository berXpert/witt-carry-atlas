from collections import Counter
from itertools import product
from math import comb
from tempfile import TemporaryDirectory
from pathlib import Path
from subprocess import check_output, run
import sys
here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent / 'atlas'))
from audit import kernel, solve


def rows(exe, d, n):
    delta, weights = kernel(d)
    data = " ".join(map(str,solve()))+f"\n{delta} {n} {len(weights)}\n"
    data += "".join(f"{u} {v}\n" for u,v in weights)
    out = check_output([exe],input=data,text=True).splitlines()
    assert int(out[0]) == 0 and len(out) == n+2
    return (2 if delta == d else 4), [list(map(int,s.split())) for s in out[1:]]

def merge(*rows):
    out = [0]*max(map(len,rows))
    for row in rows:
        for i,v in enumerate(row):
            out[i] += v
    return out


def multiply(a,b):
    out = [0]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        if v:
            for j,w in enumerate(b):
                out[i+j] += v*w
    return out


def factors(n, same):
    out = [1]
    for j in range(1,n+1):
        if ((j-n)%2 == 0) == same:
            L = 3**(j-1)
            out = merge(out,[0]*L+out,[0]*(2*L)+out)
    return out


def signed_step(X,U,n):
    # X and U are ordinary coefficient lists in Y. Output at level n+2.
    L = 3**(n+1)
    assert len(U) == L
    eps = (-1)**((n+2)//2+1)
    correction = multiply(multiply([-1,1],factors(n,True)),[-v for v in U[::-1]]+U)
    return merge([0]*L+X,[eps*v for v in correction])


def balanced(row):
    if len(row) == 1:
        return row
    h = len(row)//3
    a,b,c = row[:h],row[h:2*h],row[2*h:]
    return (balanced(merge(a,b,c))+balanced([v-u for u,v in zip(a,c)])+
            balanced(merge(a,c)))


def first(row):
    return next((i for i,v in enumerate(row) if v%3),None)


def detect(U,n):
    L = 3**(n+1)
    b = len(factors(n+2,False))-1
    diff = [v-w for v,w in zip(U,U[::-1])]
    for start,row in [(L,diff),(2*L,U)]:
        moments = balanced(row)
        j = first(moments)
        if j is not None:
            assert (start+j)%2 == 0
            weight = (-1)**((n+2)//2+1)
            k = j
            while k:
                if k%3 == 2:
                    weight *= -1
                k //= 3
            return start+j-b, weight*moments[j]%3
    return None


def direct(row):
    for k in range(len(row)):
        x = sum(comb(i,k)*row[i] for i in range(k,len(row)))%3
        if x:
            return k,x
    return None


def synthetic():
    counts = Counter()
    for U in product(range(3),repeat=9):
        U = list(U)
        row = U[::-1]+[-a-b for a,b in zip(U,U[::-1])]+U
        pred = detect(U,1)
        assert direct(row) == ((pred[0]+6,pred[1]) if pred else None)
        if U == U[::-1]:
            o,a,d,b,c = U[4:]
            tests = [o+2*(a+b+c+d),2*(a+c+d),2*(c-d),2*(b+c+d),2*(c+d)]
            r = first(tests)
            assert pred == (None if r is None else (12+2*r,(-1)**r*tests[r]%3))
        counts[pred[0] if pred else 0] += 1
    assert counts == {0:1,**{4+2*i:2*3**(8-i) for i in range(9)}}
    print("synthetic at 4,6,...,20,zero:",*[counts[i] for i in range(4,21,2)],counts[0])


def verify(exe,d,nmax):
    den, rr = rows(exe,d,nmax)
    N = (32 if d%2 else 16)*d*d
    m = 3**nmax
    t = next(i for i in range(m) if N*pow(16,i,3*m)%(3*m) in (1,3*m-1))
    X = []
    for n,row in enumerate(rr):
        m = 3**n
        assert len(row) == m and sum(row) == 0
        rotated = [row[(t+i-m//2)%m] for i in range(m)]
        assert rotated == rotated[::-1]
        L = m//3
        eps = (-1)**(n//2+1)
        if n<2:
            x = [eps*v for v in rotated]
        else:
            x = signed_step(X[n-2],rotated[2*L:],n-2)
        X.append(x)
        B = factors(n,False)
        assert multiply(B,x) == [eps*v for v in rotated]
        assert len(x) == m-len(B)+1
        pair = direct(row)
        result = direct(x)
        assert result == (None if pair is None else (pair[0]-len(B)+1,eps*pair[1]%3))
        if n>=2 and first(X[n-2]) is None:
            assert detect(rotated[2*L:],n-2) == result
            if (n==3 and (result is None or result[0]>=12)) or n==5:
                U = rotated[2*L:]
                assert first([u-v for u,v in zip(U,U[::-1])]) is None or n==5
                if n==3:
                    print(d,"top center to right",*[v*pow(den,-1,3)%3 for v in U[4:]])
                else:
                    print(d,"level 5 first raw",pair[0],"difference index",pair[0]-L)
        if n>=2:
            previous = direct(X[n-2])
            if previous:
                assert result == previous
    p,q = [direct(X[i]) for i in (nmax,nmax-1)]
    print(d,"plus",p[0],p[1]*pow(den,-1,3)%3,"minus",q[0],q[1]*pow(den,-1,3)%3)
    return p[0],q[0]


def main():
    synthetic()
    with TemporaryDirectory() as tmp:
        exe = Path(tmp)/'rows'
        run(['c++','-O3','-std=c++17','-Wall','-Wextra','-Werror',
             here/'rows.cpp','-o',exe],check=True)
        for d,expected in [(299,4),(154,6),(257,8),(1745,8),(1858,4),
                           (22466,12),(25987,14),(9170,16),(160906,18),(115426,28)]:
            p,q = verify(exe,d,5 if d in (299,115426) else 3)
            assert p == expected


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    main()
