"""Graph numerator on all silent level-nine unit words."""
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from runpy import run_path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[1]
support = run_path(str(root/"support/check.py"))
load = run_path(str(root/"prefix/ties.py"))["load"]
cube = run_path(str(root/"realize/predict.py"))["cube"]
width = 2187


def mul(a,b,n):
    assert n <= min(len(a),len(b)) and 4*n < 2**24
    def pack(v):
        p = bytearray(3*n)
        p[::3] = v[:n]
        return int.from_bytes(p,"little")
    u = (pack(a)*pack(b)).to_bytes(6*n,"little")
    return bytes((x+y+z)%3 for x,y,z in zip(u[:3*n:3],u[1:3*n:3],u[2:3*n:3]))


def extend(A,B,m,a,b):
    k,n = m+width,3*m+width
    assert width <= 3*m and len(A)==len(B)==k
    Y = bytes((p-a*q)%3 for p,q in zip(B,mul(A,A,k)))
    X,W = bytearray(cube(A,n)),bytearray(cube(Y,n))
    fourth = mul(cube(A,k),A,k)
    for i,(u,v) in enumerate(zip(fourth,mul(Y,Y,k)),2*m):
        X[i] = (X[i]+a*u-b*v)%3
    if n>4*m:
        for i,v in enumerate(mul(fourth,A,n-4*m),4*m):
            X[i] = (X[i]+v)%3
        for i,v in enumerate(mul(W,Y,n-4*m),4*m):
            W[i] = (W[i]+b*v)%3
    return bytes(X),bytes(W)


def compare(A,B,m,s):
    n = m+width
    assert B[0]==s and A[0] and len(A)==len(B)==n
    g = bytes(s*x%3 for x in A)
    g2 = mul(g,g,n)
    e = bytes((s*x-y)%3 for x,y in zip(B,g2))
    assert not any(e[:2*m//3])
    h = bytearray(mul(mul(cube(g,n),g2,n),bytes(s*x%3 for x in B),n))
    for i in range(0,n,3):
        h[i] = (h[i]+e[(2*m+i)//3])%3
    assert not any(h[:m])
    # Check the linear formula against the full H calculation at every offset.
    assert not any(A[1:2*m//3]) and not any(B[1:2*m//3]) and n <= 4*m//3
    for r in range(width):
        v = g[0]*(s*B[m+r]-A[0]*A[m+r])
        if r%3==0:
            i = m+r//3
            v += s*B[i]+A[0]*A[i]
        assert v%3 == h[m+r]
    j = next(i for i in range(m,n) if h[i])
    return j-m,h[j],(-g[0]*h[j])%3


def seed(driver,prefix):
    _,(a,b) = next(load(driver,{prefix:5*729+width-1}))
    assert not any(a[:1458]) and not any(b[:2916])
    return bytes(a[1458:2187+width]),bytes(b[2916:])


def batch(job):
    driver,prefix,words = job
    base = seed(driver,prefix)
    rows = []
    for w,s in words:
        A,B = base
        for i in range(13,len(w),2):
            A,B = extend(A,B,3**(i//2),*map(int,w[i:i+2]))
        rows.append((w,s,*compare(A,B,3**(len(w)//2),s)))
    return rows


def main():
    groups = defaultdict(list)
    ties = 0
    for w,a,b in support["histories"](9):
        if b[0]:
            ties += 1
            if support["first"](a,b) is None:
                groups[w[:13]].append((w,b[0]))
    print("ties silent prefixes",ties,sum(map(len,groups.values())),len(groups),flush=True)
    print("word trigger offset H-lead normalized-lead")
    counts = Counter()
    with ProcessPoolExecutor(int(sys.argv[2])) as pool:
        for rows in pool.map(batch,[(sys.argv[1],p,ws) for p,ws in groups.items()]):
            for row in rows:
                counts[row[2]] += 1
                print(*row,flush=True)
    print("counts",sorted(counts.items()))


if __name__=="__main__":
    main()
