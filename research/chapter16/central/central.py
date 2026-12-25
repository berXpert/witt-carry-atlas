"""Extract row and column witnesses over F3 for the central cuts."""
from pathlib import Path
import sys
from math import log2

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'high'))
from check import read, rank


def pivots(rows):
    basis = {}
    for i, row in enumerate(rows):
        v = list(row)
        for j, p in enumerate(v):
            if not p:
                continue
            if j not in basis:
                basis[j] = [p*x%3 for x in v]
                yield i, j
                break
            v[j:] = [(x-p*y)%3 for x,y in zip(v[j:],basis[j][j:])]


def det(rows):
    a = [list(r) for r in rows]
    value = 1
    for i in range(len(a)):
        j = next(k for k in range(i,len(a)) if a[k][i])
        if i != j:
            a[i],a[j] = a[j],a[i]
            value = -value
        value *= a[i][i]
        for k in range(i+1,len(a)):
            c = a[k][i]*a[i][i]%3
            if c:
                a[k] = [(x-c*y)%3 for x,y in zip(a[k],a[i])]
    return value%3


def witness(rows, size):
    pp = list(pivots(rows))
    assert len(pp) == size
    ri,ci = map(sorted,zip(*pp))
    d = det([[rows[i][j] for j in ci] for i in ri])
    assert d != 0
    return d,ri,ci


def compare(t):
    n = len(t[0])
    assert len(set(t)) == len(t) == 3**n
    assert all(len(r)==n and max(r)<=2 for r in t)
    for k in range(n):
        width = 3**(n-1-k)
        for i in range(0,len(t),3*width):
            assert all(t[i+h][k]==(t[i][k]+(-1)**(n-k)*(h//width))%3
                       for h in range(3*width))
    a = (n-1)//2
    b = a+1
    P,Q = 3**a,3**(n-a)
    # Columns ordered by decreasing probe index then numeric suffix.
    left = [bytes(t[i*Q+j][k] for k in (n-1,n-2) for j in range(Q)) for i in range(P)]
    last = len(list(pivots(r[:Q] for r in left)))
    ld,_,lc = witness(left,P)
    # Evaluate g_i by varying only the intervening digits, with digit i zero.
    G = [[t[x*3**(n-b)+u*3**(n-i+1)][i-1]
          for i in range(b+1,n+1) for u in range(3**(i-b-1))] for x in range(3**b)]
    # Kill the constant, earlier probes and the common slope in digit b.
    R = [[(y-z-x%3*(s-r))%3 for y,z,s,r in zip(row,G[x-x%3],G[1],G[0])]
         for x,row in enumerate(G) if x%3 and x!=1]
    count = (3**(n-b)-1)//2
    rd,rr,_ = witness(R,count)
    ranks = [rank(t,j) for j in range(1,n+1)]
    assert ranks == [min(3**j,j+1+(3**(n-j)-1)//2) for j in range(1,n)]+[n]
    print(n,'ranks',*ranks,'cost',round(sum(map(log2,ranks)),6))
    print('left',a,'last',last,'last_two',P,'det',ld,'cols',*lc)
    print('right',b,'residual',len(R),count,'det',rd,'rows',*rr)


if __name__=='__main__':
    for path in sys.argv[1:]:
        compare(read(Path(path).read_bytes()))
