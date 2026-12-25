"""Direct integer ghost tables and modular elimination. Python 3.10+."""
from collections import Counter
from itertools import combinations
from math import comb, factorial, prod
from pathlib import Path
from runpy import run_path

table = run_path(str(Path(__file__).resolve().parents[1]/'independence/check.py'))['table']


def insert(basis, row, p):
    for i in sorted(basis):
        if row[i]:
            row = [(x-row[i]*y)%p for x,y in zip(row,basis[i])]
    for i,x in enumerate(row):
        if x:
            basis[i] = [(v*pow(x,-1,p))%p for v in row]
            return i,x
    return None


def restricted(p,n,s,m):
    if not m:
        return 0
    if m==p**n:
        return len(s)
    q=p**(n-1)
    k,r=divmod(m,q)
    c=Counter(x%q for x in s)
    return sum(min(k,v) for v in c.values())+restricted(p,n-1,[x for x in c if c[x]>k],r)


def count(p,n,m):
    if m==0 or m==p**n:
        return 1
    q=p**(n-1)
    k,r=divmod(m,q)
    return count(p,n-1,r)*comb(p,k)**(q-r)*comb(p,k+1)**r


def check(p,n):
    N=p**n
    words=table(p,n)
    digits=lambda u:[u//p**i%p for i in range(n)]
    words=[words[sum(v*p**(n-i-1) for i,v in enumerate(digits(u)))] for u in range(N)]
    schedule=[]
    pivots=[]
    for i in range(N):
        a=digits(i)
        if not i:
            loss,lead=1,-1
        else:
            r=next(j for j,x in enumerate(a,1) if x)
            loss=1+(p-1)*(n+1-r)+sum(v*(p**j-1) for j,v in enumerate(a,1))
            lead=(-1)**(n+1-r)*pow(a[r-1],-1,p)
        schedule.append(p*N-loss)
        pivots.append(lead*prod(factorial(v) for v in a)%p)
    minor=[[row[j] for j in schedule] for row in words]
    basis={}
    for i,row in enumerate(minor):
        assert insert(basis,row,p)==(i,pivots[i])
    for j in range(1,n+1):
        width=p**j
        basis={}
        index=0
        for degree in reversed(range(p*N)):
            for start in range(0,N,width):
                insert(basis,[row[degree] for row in words[start:start+width]],p)
            index+=int(degree in schedule)
            assert len(basis)==min(index,width)
    if N<=9:
        counts=Counter()
        for size in range(N+1):
            for subset in combinations(range(N),size):
                basis={}
                for m in range(N+1):
                    if m:
                        insert(basis,[minor[i][m-1] for i in subset],p)
                    assert len(basis)==restricted(p,n,subset,m)
                    if size==m==len(basis):
                        counts[m]+=1
        assert all(counts[m]==count(p,n,m) for m in range(N+1))
    print(p,n,N,'OK')


if __name__=='__main__':
    for p,last in [(2,5),(3,4),(5,2),(7,2)]:
        for n in range(1,last+1):
            check(p,n)
