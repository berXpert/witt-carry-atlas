"""Transport tied corrections from the previous linear system."""
from pathlib import Path
from functools import lru_cache
from runpy import run_path
import sys

previous=run_path('../cost32/forms.py')
descend=previous['descend']
step=descend.__globals__['step']
F=previous['F']

@lru_cache(65536)
def cached(stages,plus,l,g,d,path):
    # Preserve direct P,Q terms in each division. Before that suffix
    # the multiplier is transported by an ordinary row-matrix product.
    if len(stages)<=d:
        return previous['cached'](stages,plus,l,g,d,path)
    p,q,v=stages[0]
    x,y=cached(stages[1:],plus,l,g,d,path)
    return F(x)+p*l*(1+q*v)*x+p*l*F(y), q*v*x+F(y)

@lru_cache(16384)
def row(u):
    if len(u)==1:return (3-u[0],),(u[0],)
    return step(*row(u[:-2]),*u[-2:])

@lru_cache(16384)
def errors(u):
    A,B=row(u[:-2])
    p,q=u[-2:]
    z=(B[0]-p)%3
    l=A[0]
    x=A[1]
    y=B[1]+p*l*x
    out=[(-q*(y*y+z*p*x*x),-p*x*x+q*z*z)]
    for r in range(1,17):
        a=A[r+1] if len(A)>r+1 else 0
        t1=B[r+1]+p*l*a if len(A)>r+1 else 0
        t=B[r]+p*l*A[r] if len(A)>r else 0
        out.append((q*(y*t1+z*p*x*a),p*x*a+q*z*t))
    return out

@lru_cache(65536)
def routes(stages,plus,l,g,d,path,wide):
    cap=4782969 if plus else 387420489//3**d
    events=[]
    for i in range(len(stages),-1,-1):
        x,y=cached(stages[i:],plus,l,g,d,path)
        tx,ty=(729*3**(i-1),2187*3**(i-1)) if i else (729 if wide else 410,729)
        for f,t,h in ((x,tx,0),(y,ty,1)):
            j=f.first()
            if j<20:events.append((t*3**j,i,h,f.x[j]))
    cut=min([cap]+[e[0] for e in events])
    assert plus or 2*cut<cap
    return cut,x.trits(),y.trits(),tuple(e[1:] for e in events if e[0]==cut)

def make(w,s,g,d,plus=0):
    u=tuple(int(x)*s%3 for x in w)
    l=3-u[0]
    v=u[0]
    stages=[]
    for i in range(1,len(u),2):
        p,q=u[i:i+2]
        v=(v-p)%3
        if i==13:wide=(1+q*v)%3==0
        if i>=15:stages.append((p,q,v))
    assert plus or (v-g)%3==1
    path=()
    if g==1:
        _,rows=descend(w,s,g)
        assert rows[d][2]==0
        path=tuple(rows[:d])
    else:assert not d
    cut,x,y,ties=routes(tuple(stages),plus,l,g,d,path,wide)
    terms=[0]*17
    for i,h,r in ties:
        if i:
            for j,a in enumerate(errors(u[:15+2*i])):
                terms[j]+=a[h]*r
    tags=','.join(str(i)+'xy'[h] for i,h,r in ties)
    return d,cut,x,y,''.join(str(c%3) for c in terms),tags or '-'

if __name__=='__main__':
    if len(sys.argv)>1:
        for line in Path(sys.argv[1]).read_text().splitlines():
            prefix,tail,p,*_=line.split()
            w=''.join(str(int(c)+1) for c in f'{int(prefix):011b}')+tail
            print(w,1,*make(w,1,0,0,int(p)))
    else:
        for line in Path('descent.txt').read_text().splitlines()[:-5]:
            w,s,g,d=line.split()
            s=int(s)
            a=make(w,s,int(g),int(d))
            print(w,s,*a)
            print(w.translate(str.maketrans('12','21')),3-s,*a)
