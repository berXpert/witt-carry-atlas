"""Contact replay. Pass compiled contrast executable and ancestry census directory."""
from itertools import product
from pathlib import Path
from subprocess import check_output
from collections import Counter
import sys
L=['12220220','122112220220','12220220220220','12221222220220','12222222220220']
S=['12201','21102']
G=['11122','11222','22111','22211']
def neg(w):return w.translate(str.maketrans('12','21'))
def calc(lines,cap):
    x=''.join(f'{w} {m} {b}\n' for w,m,b in lines)
    raw=check_output([sys.argv[1],str(cap)],input=x,text=True).splitlines()
    assert len(raw)==len(lines)
    return [tuple(map(int,v.split()[1:])) for v in raw]

def targets():
    obs={}
    folder=Path(__file__).resolve().parents[1]/'cover'
    for line in (folder/'results.txt').read_text().splitlines():
        f=line.split()
        if len(f)>9 and f[0].startswith(L[1]) and f[0][12:] in S+G:
            obs[f[0]]=max(map(int,f[6:8])),max(map(int,f[8:10]))
    for line in (folder/'checked19.txt').read_text().splitlines():
        f=line.split()
        obs[f[0]]=int(f[3]),int(f[4])
    for w,r in zip(L[1:],[486,972,1458,1458]):
        for i,t in enumerate([w,neg(w)]):
            W,U,V,N=calc([(t,0,0),(t[:-1],1,0),(t[:-2],2,int(t[-2])),(t[:-2],2,0)],4*r+1)
            j=W[3]
            assert W[:3]==(r,3*r,11*r//3)
            assert U==(r,5*r//3,5*r//3,j)
            assert V==(5*r//9,r,r,j)
            assert 0<=3*j<2*r
            for s in S+G:
                assert obs[w+s][i]==(39*r+j if s in S else 45*r+3*j)
            print(t,r,j,N[3],flush=True)

def controls(n):
    def census(k):return (Path(sys.argv[2])/f'atlas{k}').open()
    with census(n) as f:raw=[tuple(map(int,l.split())) for l in f]
    words=[''.join(x)+'0' for x in product('012',repeat=n-1)]
    pool=[w for w in words if raw[int(w,3)][1]==3*raw[int(w,3)][0]]
    rows=calc([(w,0,0) for w in pool],max(4*raw[int(w,3)][0] for w in pool)+1)
    cases=[(w,r,j) for w,(r,e,f,j) in zip(pool,rows) if 3*f==11*r]
    target={int(w+s,3) for w,r,j in cases for s in G+S}
    with census(n+5) as f:obs={i:tuple(map(int,l.split())) for i,l in enumerate(f) if i in target}
    for w,r,j in cases:
        assert 0<=j<=r
        for s in S+G:
            d,e,p,q=obs[int(w+s,3)]
            assert e==2*d and p!=q and max(p,q)==(39*r+j if s in S else 45*r+3*j)
    print(n,len(words),len(pool),len(cases),Counter(j for _,_,j in cases))
    if n==8:
        for w in (L[0],neg(L[0])):
            U,V,N=calc([(w[:-1],1,0),(w[:-2],2,int(w[-2])),(w[:-2],2,0)],217)
            assert (w,54,U[3]) in cases and U[3]==V[3]
            print(w,54,U[3],N[3])
if __name__=='__main__':
    for n in range(4,9):controls(n)
    targets()
