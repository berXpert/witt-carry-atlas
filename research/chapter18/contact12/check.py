"""Level-eight unit histories, with direct ghosts at level six."""
from collections import Counter
from pathlib import Path
from runpy import run_path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[1]
support = run_path(str(root/"support/check.py"))
load = run_path(str(root/"nine/check.py"))["load"]
ops = run_path(str(root/"realize/predict.py"))
mul, cube = ops["mul"], ops["cube"]
width = 487


def extend(A, B, m, a, b):
    n = 3*m + width
    k = m + width
    assert width <= m and len(A) == len(B) == k
    Y = bytes((p-a*q)%3 for p,q in zip(B,mul(A,A,k)))
    X = bytearray(cube(A,n))
    for i,(u,v) in enumerate(zip(mul(cube(A,k),A,k),mul(Y,Y,k)),2*m):
        X[i] = (X[i]+a*u-b*v)%3
    return bytes(X), cube(Y,n)


def compare(A, B, m, s):
    n = m+width
    assert B[0] == s and A[0] and len(A) == len(B) == n
    g = bytes(s*x%3 for x in A)
    e = bytes((s*x-y)%3 for x,y in zip(B,mul(g,g,n)))
    assert not any(e[:2*m//3])
    g5 = mul(cube(g,n),mul(g,g,n),n)
    h = bytearray(mul(g5,bytes(s*x%3 for x in B),n))
    for i in range(0,n,3):
        h[i] = (h[i]+e[(2*m+i)//3])%3
    assert not any(h[:m])
    j = next(i for i in range(m,n) if h[i])
    return j-m, h[j], (-g[0]*h[j])%3


def main(driver):
    quiet = {}
    ties = 0
    for w,a,b in support["histories"](8):
        if b[0]:
            ties += 1
            if support["first"](a,b) is None:
                quiet[w] = b[0]
    jobs = {w[:13]:5*729+width-1 for w in quiet}
    print("ties silent prefixes",ties,len(quiet),len(jobs),flush=True)
    seeds = {}
    for w,(a,b) in load(driver,jobs):
        assert not any(a[:1458]) and not any(b[:2916])
        seeds[w] = bytes(a[1458:2187+width]),bytes(b[2916:])
    counts = Counter()
    print("word trigger offset H-lead normalized-lead")
    for w,s in quiet.items():
        A,B = seeds[w[:13]]
        for i,m in [(13,729),(15,2187)]:
            A,B = extend(A,B,m,*map(int,w[i:i+2]))
        j,h,c = compare(A,B,6561,s)
        counts[j] += 1
        print(w,s,j,h,c)
    print("counts",sorted(counts.items()))


if __name__ == "__main__":
    main(sys.argv[1])
