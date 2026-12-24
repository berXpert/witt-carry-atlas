"""Finite witnesses for the signed-degree and ordinary Selmer comparison."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "recursive"))
from check import rows, direct


def weights(n):
    odd = sum(2*3**(j-1) for j in range(1,n+1,2))
    even = sum(2*3**(j-1) for j in range(2,n+1,2))
    assert 1+odd+even == 3**n
    return odd, even


def selmer(n, k):
    odd, even = weights(n)
    return 2 + min(odd, even+k-2)


def graph_test():
    # Kernel of multiplication by T^a on the first r terms of the discrete dual.
    # For every unit u mod T^5, impose that T^a u lands in the first s terms.
    from itertools import product
    count = 0
    for high in product(range(3),repeat=4):
        for lead in (1,2):
            u = (lead,)+high
            for r in range(6):
                for a in (0,2,4,6):
                    counts = [0]*(r+1)
                    for v in product(range(3),repeat=r):
                        w = [sum(v[i+j]*c for j,c in enumerate(u)
                                 if i+j<r)%3 for i in range(a,r)]
                        t = max((i+1 for i,x in enumerate(w) if x),default=0)
                        counts[t]+=1
                    for s in range(r+1):
                        assert sum(counts[:s+1]) == 3**min(r,s+a)
                        count+=1
    print("finite graph dimension checks",count)
    for n in range(1,12):
        u,w = weights(n)
        b,q = (w,u+1) if n%2 else (u,w+1)
        assert q-b == (3**n + 2 - (-1)**n)//2
        for k in range(2,250,2):
            degree = k if n%2 else 2
            assert min(q+1-b,degree)<=selmer(n,k)-b<=degree


def run_rows():
    # Reuse the exact integer Manin rows from 14.2. No point or height inputs.
    with TemporaryDirectory() as tmp:
        exe = Path(tmp)/"rows"
        run(["c++","-O3","-std=c++17",here.parent/"recursive/rows.cpp","-o",exe],
            check=True)
        for d,k in ((22466,12),(25987,14),(9170,16),(160906,18),(115426,28)):
            n = 5 if k>20 else 3
            den, raw = rows(exe,d,n)
            assert den==4
            assert direct(raw[2])[0]-weights(2)[0]==2
            assert direct(raw[n])[0]-weights(n)[1]==k
            # In a row of length 3^i, Phi_(3^i) divides iff all three blocks agree.
            witnesses=[]
            for i in (1,3):
                row=raw[i]
                m=3**(i-1)
                assert sum(row)==0
                j=next(j for j in range(m) if len(set(row[j::m]))>1)
                witnesses.append([j,*row[j::m]])
            print(d,"primitive witnesses",witnesses,"degrees",k,2)
            print("Sha[3] dimensions from theorem, n=1..5",
                  [selmer(i,k)-2 for i in range(1,6)])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    graph_test()
    run_rows()
