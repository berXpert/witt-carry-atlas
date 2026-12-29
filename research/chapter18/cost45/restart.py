"""Direct row-17 restart to the first ordinary error, no initial zeros."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys

def words():
    for d,k,g,s,b,w in map(str.split,Path('pending.txt').read_text().splitlines()):
        if d!='0':continue
        assert g=='2'
        for p in product('12',repeat=w.count('*')):
            yield w.replace('*','%s')%p,int(s),int(k),int(b)

keys=sorted({w[:17] for w,*_ in words()})
assert 34993*3**40<2**128 and 22*3**20<2**64
data={}
with open(sys.argv[1]) as f:
    for key in keys:
        A,B=(bytes(map(int,c)) for c in next(f).split())
        assert len(A)==len(B)==34993
        data[key]=(A,B)
    assert not f.read()

def check(word,s,K):
    u=[s*int(c)%3 for c in word]
    v=u[0]
    l=3-v
    a=b=0
    A,B=data[word[:17]]
    steps=[]
    for i,(p,q) in enumerate(zip(u[1::2],u[2::2]),1):
        v=(v-p)%3
        t=b+p*l*a
        if i>8:steps.append((i,p,q,v,-q*(t*t+v*p*a*a),-p*a*a+q*v*v))
        a,b=(a+p-q*v*v)%3,t%3
        if i==8:
            assert (s*A[13122]%3,s*B[26244]%3)==(l,v)
            assert (s*A[17496]%3,s*B[30618]%3)==(a,b)
    assert not v
    x=[2]+[0]*20
    y=[2*l%3,2,0,1,0,1]+[0]*15
    errors=Counter()
    for i,p,q,v,ex,ey in reversed(steps):
        for side,poly,err in [(0,x,ex),(1,y,ey)]:
            for j,c in enumerate(poly):
                if c:errors[3**(i-2+side+j)]+=s*c*err
        h=p*l
        w=q*v
        x,y=([(a+h*(1+w)*b+h*c)%3 for a,b,c in zip([0]+x,x,[0]+y)],
             [(w*b+c)%3 for b,c in zip(x,[0]+y)])
    bound=min(errors)
    assert bound==2187*3**next(i for i,(a,b) in enumerate(zip(x,y)) if a or b)
    assert bound<3**21
    out=Counter({bound:errors[bound]})
    for poly,row,start in ((x,A,19683),(y,B,32805)):
        for j,c in enumerate(poly):
            if c:
                scale=3**j
                assert start+bound//scale<len(row)
                for i,t in enumerate(row[start:start+1+bound//scale]):
                    if t:out[i*scale]+=c*t
    hit=min((i for i,c in out.items() if c%3),default=-1)
    assert hit<0 or hit>=K
    return bound,hit

def prior_stops():
    for line in Path('zero.txt').read_text().splitlines():
        _,t,k,_,n=line.split()
        if t[46]=='0':yield int(k),int(t[47]),int(n)
untied=Counter()
for k,t,n in prior_stops():
    if not t:untied[k]+=n
hist=Counter()
late=Counter()
left=[]
for w,s,k,b in words():
    bound,hit=check(w,s,k)
    hist[k,b,bound,hit]+=1
    if hit<0:left.append(f'{w} {s} {k} {b} {bound}')
    elif hit<2*k:late[k]+=1
for k in untied:
    assert late[k]<=sum(n for t,v,n in prior_stops() if t==k and v)
Path(sys.argv[2]).write_text(''.join(x+chr(10) for x in sorted(left)))
print('keys',len(keys),'total',sum(hist.values()),'unresolved',sum(v for k,v in hist.items() if k[-1]<0))
for key,v in sorted(hist.items()):print(*key,v)
