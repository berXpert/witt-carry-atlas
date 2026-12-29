"""Collect correction terms before imposing the row-15 precision limits."""
import sys
sys.path.insert(0,'../cost46')
from transport import *

def plan(w,s,k):
    x,y,h,_,tags=tied(w,s,k,0)
    u=tuple(int(v)*s%3 for v in w)
    l=3-u[0]
    terms=Counter()
    def send(i,side,d,c):
        if i==1:
            terms[side,d,0]+=c
            return
        p,q=u[11+2*i:13+2*i]
        v=(row(u[:11+2*i])[1][0]-p)%3
        terms[i*2+side,d,0]+=c
        if side:
            send(i-1,0,3*d,c*p*l)
            send(i-1,1,3*d,c)
        else:
            send(i-1,0,3*d,c)
            send(i-1,0,d,c*p*l*(1+q*v))
            send(i-1,1,d,c*q*v)
    for side,f in enumerate((x,y)):
        for j in range(h,len(f)):
            terms[side,3**(j-h+2),13122]+=int(f[j])
    edge=0
    for i,kind,r in tags:
        A,B=row(u[:13+2*i])
        a,b=u[13+2*i:15+2*i]
        z=(B[0]-a)%3
        t=B[1]+a*l*A[1]
        d=3**(3-i-kind)
        t2=B[2]+a*l*A[2]
        edge-=r*(a*A[2]**2+b*z*a*A[1]**2 if kind else b*(t2**2+z*a*A[2]**2))
        m=r*b*(z if kind else t)
        send(i,1,d,m)
        send(i,0,d,m*a*l)
        send(i,0,d*(3 if kind else 1),r*a*A[1]*(1 if kind else b*z))
    # Additional errors from evaluating intermediate inputs.
    for (slot,d,_),m in terms.items():
        if slot<4 or not m%3:continue
        i,kind=slot//2-1,slot%2
        start=d*729*3**(i-1+kind)
        assert start>=2187
        if start==2187:
            edge+=m*lib['errors'](u[:15+2*i])[0][kind]
    # Second joint guard. Coefficients for X(j/9), Y(j/3)
    # and the shifted fourth power in Y(1458+j/9).
    v=u[14]*row(u[:15])[1][0]%3
    assert (terms[0,9,0]*(1+v)+terms[1,3,0]+terms[1,9,13122]*v)%3==0
    return h,edge*s%3,tuple(sorted((*key,m%3) for key,m in terms.items() if m%3 and key[0]<2))

def jobs():
    for w,s,k,d in map(str.split,Path('../cost46/positive.txt').read_text().splitlines()):
        assert d=='0'
        yield w,int(s),int(k)

from functools import lru_cache
@lru_cache(4096)
def evaluate(pair,edge,terms):
    terms=[t for t in terms if t[1]<=16766]
    for j in range(3645):
        v=edge if j==2187 else 0
        for side,d,b,c in terms:
            t,r=divmod(j+b,d)
            if r:continue
            if not b:assert t<(405,1215)[side]
            v+=c*pair[side][t]
        if v%3:return j,v%3
    return -1,0

plans={}
for w,s,k in jobs():
    key=int(w[:11].translate(str.maketrans('12','01')),2),w[11:15]
    plans.setdefault(key,[]).append((w,s,k,plan(w,s,k)))
stats=Counter()
silent=Counter()
with open(sys.argv[1]) as f:
    for line in f:
        z,p,t,A,B=line.split()
        if not int(z) or (int(p),t) not in plans:continue
        pair=bytes(map(int,A)),bytes(map(int,B))
        for w,s,k,(h,edge,terms) in plans[int(p),t]:
            j,v=evaluate(pair,edge,terms)
            assert j!=0
            stats[h,j,v]+=1
            if j<0:silent[w,s,k]+=1
assert sum(stats.values())==402*192
for key,n in sorted(stats.items()):print(*key,n)
assert all(n==402 for n in silent.values())
Path(sys.argv[2]).write_text(''.join(f'{w} {s} {k} 0\n' for w,s,k in sorted(silent)))
