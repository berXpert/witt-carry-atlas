"""Linear midpoint forms for both branches at 51 units."""
from functools import lru_cache
import sys
from runpy import run_path
descend=run_path('../cost28/descend.py')['descend']
from pathlib import Path

class Form:
    def __init__(self,*terms):
        self.x=tuple(terms)
    def __add__(self,b):
        from itertools import zip_longest
        return Form(*((x+y)%3 for x,y in zip_longest(self.x,b.x,fillvalue=0)))
    def __rmul__(self,c):
        return Form(*(x*c%3 for x in self.x))
    def __sub__(self,b):return self+(-1)*b
    def first(self):return next((i for i,x in enumerate(self.x) if x),20)
    def trits(self):return ''.join(map(str,self.x)).ljust(20,'0')

def F(x):return Form(0,*x.x)
zero=Form()
one=Form(1)
def make(w,s,g,depth,plus=0):
    digits=[int(x)*s%3 for x in w]
    l=3-digits[0]
    v=digits[0]
    stages=[]
    for i in range(1,len(w),2):
        p,q=digits[i:i+2]
        v=(v-p)%3
        if i==13:wide=(1+q*v)%3==0
        if i>=15:stages.append((p,q,v))
    assert plus or (v-g)%3==1
    if g==1:
        _,path=descend(w,s,g)
        assert path[depth][2]==0
    assert g==1 or depth==0
    A,B=(l,),(digits[0],)
    step=descend.__globals__['step']
    errors=[(0,0)]
    next_errors=[(0,0)]
    third_errors=[(0,0)]
    series=[[]]
    for i in range(1,len(w),2):
        p,q=digits[i:i+2]
        if i>=15:
            v3=A[3]
            j3=B[3]+p*l*v3
            z=(B[0]-p)%3
            u=A[1]
            t=B[1]+p*l*u
            v=A[2]
            z2=B[2]+p*l*v
            extra=[]
            for r in range(1,17):
                i1=A[r+1] if len(A)>r+1 else 0
                j1=B[r+1]+p*l*i1 if len(A)>r+1 else 0
                j0=B[r]+p*l*A[r] if len(A)>r else 0
                extra.append((q*(t*j1+z*p*u*i1),p*u*i1+q*z*j0))
            series.append(extra)
            third_errors.append((q*(t*j3+z*p*u*v3),p*u*v3+q*z*z2))
            next_errors.append((q*(t*z2+z*p*u*v),p*u*v+q*z*t))
            errors.append((-q*(t*t+z*p*u*u),-p*u*u+q*z*z))
        A,B=step(A,B,p,q)
    cut=1594323 if plus else 129140163//3**depth
    events=[]
    for i in range(len(stages),-1,-1):
        x,y=cached(tuple(stages[i:]),plus,l,g,depth,tuple(path[:depth]) if depth else ())
        tx,ty=(729*3**(i-1),2187*3**(i-1)) if i else (729 if wide else 410,729)
        cut=min(cut,tx*3**x.first(),ty*3**y.first())
        for f,t,h in ((x,tx,0),(y,ty,1)):
            if f.first()<20:
                events.append((t*3**f.first(),i,h,f.x[f.first()]))
    add=[0]*16
    correction=0
    follow=0
    third=0
    tags=[]
    for t,i,h,r in events:
        if t!=cut:continue
        tags.append(str(i)+'xy'[h])
        if i:
            correction+=r*errors[i][h]
            for j in range(16):add[j]+=r*series[i][j][h]
            third+=r*third_errors[i][h]
            follow+=r*next_errors[i][h]
    assert add[0]%3==follow%3 and add[1]%3==third%3
    assert not plus or 0 < cut <= 1594323
    if not plus:assert 2*cut < 129140163//3**depth
    return depth,cut,x.trits(),y.trits(),''.join(str(v%3) for v in [correction]+add),','.join(tags) or '-'


@lru_cache(65536)
def cached(stages,plus,l,g,depth,path):
    def run(x,y):
        pairs=[]
        for p,q,v in stages:
            pairs.append((x,y))
            x,y=F(x)+(p*l*(1+q*v))*x+(q*v)*y,F(y+p*l*x)
        if plus:return y+(plus*l)*x
        a=F(x)+2*g*l*x+y
        b=F(y+g*l*x)
        d=F(a)+b+l*a
        R=F(b)-l*F(a)
        h=F(d)+R-l*d
        z=F(R+l*d)+l*h
        T=l*(F(F(z))-F(h)-l*F(z))-h
        D=(-l)*((-l)*(T+R)+b)
        C=g*l*((-1)*D-y-(g-1)*l*x)
        for j in range(depth):
            P,Q=pairs[-1-j] if j<len(pairs) else (zero,zero)
            p,q,v,_,c,_,_=path[j]
            C=p*l*((1+q*v)*C+c*((-l)*P+q*(Q+p*l*P)))
        return C
    return run(one,zero),run(zero,one)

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
