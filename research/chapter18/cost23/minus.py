"""Sparse-slot census of the exceptional paths."""
from collections import Counter
from runpy import run_path

base=run_path('../cost22/minus.py')
previous={w+str(s)*2:lead for w,s,lead in base['failures']()}
counts=Counter()
branches=Counter()
overlap={}
for w,Z,R in base['histories'](9):
    for g0 in (1,2):
        t=(R[0]-g0)%3
        s=t or 1
        g=s*g0%3
        u=[x*s%3 for x in Z]
        v=[x*s%3 for x in R]
        for h in (-1,1):
            key=base['gate'](u[:7],v[:7],g,h,-1 if t else 1)
            if key[0]!='D':
                counts[key]+=1
                continue
            a,b=key[1]
            counts['D',a]+=1
            if a!=2:continue
            first=(-b-v[1]-(g-1)*u[0]*u[1])*g*u[0]%3
            p,q=(int(x)*s%3 for x in w[-2:])
            if g==2:
                assert v[0]==0 and first
                branches['delayed',first]+=1
            elif q==1:
                assert v[0]==2
                branches['opposite',first]+=1
            else:
                assert v[0]==2 and p==2 and w in previous
                assert first==(1-previous[w])%3 and u[0]==2 and s!=int(w[-1])
                overlap[w]=first
                branches['matching',first]+=1
print(counts)
print(branches)
assert overlap.keys()==previous.keys()
for w in sorted(overlap):
    print(w,'new slot',overlap[w],'previous slot',previous[w])
