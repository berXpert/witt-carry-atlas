"""Linear midpoint forms for the three delayed branches."""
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
def make(w,s,g,depth):
    digits=[int(x)*s%3 for x in w]
    l=3-digits[0]
    v=digits[0]
    stages=[]
    for i in range(1,len(w),2):
        p,q=digits[i:i+2]
        v=(v-p)%3
        if i==13:wide=(1+q*v)%3==0
        if i>=15:stages.append((p,q,v))
    assert (v-g)%3==1
    if g==1:
        _,path=descend(w,s,g)
        assert path[depth][2]==0
    def run(i,x,y):
        pairs=[]
        for p,q,v in stages[i:]:
            pairs.append((x,y))
            x,y=F(x)+(p*l*(1+q*v))*x+(q*v)*y,F(y+p*l*x)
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
    A,B=(l,),(digits[0],)
    step=descend.__globals__['step']
    errors=[(0,0)]
    next_errors=[(0,0)]
    for i in range(1,len(w),2):
        p,q=digits[i:i+2]
        if i>=15:
            z=(B[0]-p)%3
            u=A[1]
            t=B[1]+p*l*u
            v=A[2]
            z2=B[2]+p*l*v
            next_errors.append((q*(t*z2+z*p*u*v),p*u*v+q*z*t))
            errors.append((-q*(t*t+z*p*u*u),-p*u*u+q*z*z))
        A,B=step(A,B,p,q)
    cut=4782969//3**depth
    events=[]
    for i in range(8,-1,-1):
        x,y=run(i,one,zero),run(i,zero,one)
        tx,ty=(729*3**(i-1),2187*3**(i-1)) if i else (729 if wide else 410,729)
        cut=min(cut,tx*3**x.first(),ty*3**y.first())
        for f,t,h in ((x,tx,0),(y,ty,1)):
            if f.first()<20:
                events.append((t*3**f.first(),i,h,f.x[f.first()]))
    correction=0
    follow=0
    tags=[]
    for t,i,h,r in events:
        if t!=cut:continue
        tags.append(str(i)+'xy'[h])
        if i:
            correction+=r*errors[i][h]
            follow+=r*next_errors[i][h]
    return depth,cut,x.trits(),y.trits(),correction%3,follow%3,','.join(tags) or '-'

if __name__=='__main__':
    for line in Path('descent.txt').read_text().splitlines()[:-5]:
        w,s,g,d=line.split()
        s=int(s)
        a=make(w,s,int(g),int(d))
        print(w,s,*a)
        print(w.translate(str.maketrans('12','21')),3-s,*a)
