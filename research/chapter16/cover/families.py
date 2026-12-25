"""Match direct first failures with the strict unit-fork seed hypotheses."""
from score import load,here
from forecast import neg
import sys
from collections import Counter
sys.path.insert(0,str(here.parent/'predict'))
from candidates import bound,load as census
t=census(sys.argv[1],13)
t.update(load(sys.argv[2]))
cert=load(sys.argv[3])
counts=Counter()
for line in (here/'results.txt').read_text().splitlines():
    f=line.split()
    if len(f[0])!=17 or f[2]!='first':continue
    w=f[0]
    def side(w):
        z=w[:-1]
        r,x,y,j,k=cert[z]
        d,e,p,q=t[w]
        m=max(p,q)
        c='1' if p<q else '2'
        ok=(z[-1]!='0' and (x,y,j,k)==(2*r,3*r,4*r,10*r)
            and t[z[:-1]][0]==r and t[z][:2]==(x,y)
            and bound(t,z,1)>=18*r and bound(t,z[:-1],3)>=30*r
            and (d,e,min(p,q))==(3*r,6*r,6*r) and 15*r<2*m<18*r)
        return ok,r,c,m
    l,r,c,m=side(w)
    h,R,C,M=side(neg(w))
    assert r==R and C==neg(c) and m!=M
    kind=('skip' if c==w[-1] else 'preserve') if l and h else 'outside'
    counts[kind,f[3]]+=1
    print(w,kind,r,m,M)
print(sorted(counts.items()))
