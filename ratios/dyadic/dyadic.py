"""Construct any dyadic Witt ratio >= 1 using the carry laws in dyadic-witt.md."""
from fractions import Fraction as Q
from dataclasses import dataclass
import sys
import csv

@dataclass(frozen=True)
class Step:
    name:str
    digits:str
    d:int
    e:int
    @property
    def ratio(self):
        return Q(self.e,self.d)

def dyadic(x):
    n=x.denominator
    return (n & (n-1))==0

def inverse(x):
    """Start from x=3q dyadic in (4,6], recover the path from x=6."""
    assert dyadic(x) and 4<x<=6
    path=[]
    while x!=6:
        if 3*x<16:
            b,delta='F',16-3*x
        else:
            b,delta='E',18-3*x
        assert 0<delta<4
        h=0
        while delta<2:
            h+=1
            delta*=2
        y=8-delta
        assert 4<y<=6 and (y==6 or y.denominator<x.denominator or (h==0 and y>x)),(x,y,h,delta,b)
        path.append((b,h+(b=='F')))
        x=y
    return path[::-1]

def base(x,swap=False):
    path=inverse(x)
    if swap:
        assert Q(9,2)<x<6 and path
        b,k=path[-1]
        path[-1]=({'F':'G','E':'D'}[b],k)
    trace=[Step('seed','121',6,12)]
    for b,k in path:
        a=trace[-1]
        M=(1<<k)*a.d
        t=8*(M-a.d)+3*a.e
        assert 6*M<t<8*M
        if b=='G':assert 4*t>27*M
        end,d,e={'F':('1101011',54*M,12*t),'G':('110101',4*t,54*M),
                 'E':('1222011',54*M,6*(10*M+t)),'D':('122201',2*(10*M+t),54*M)}[b]
        assert Q(4,3)<Q(e,d)<2
        trace.append(Step(b+str(k),'0'+'10'*k+end,d,e))
    assert trace[-1].ratio==(9/x if swap else x/3)
    return trace

def finish(trace,extra=False):
    a=trace[-1]
    assert Q(4,3)<a.ratio<2
    if extra:trace.append(Step('A','0111',6*a.d,9*a.e))
    else:trace.append(Step('B','011',3*a.e,6*a.d))
    return trace

def construct(r):
    r=Q(r)
    if r<1 or not dyadic(r):
        raise ValueError('Expected a dyadic rational >= 1')
    if r==1:
        steps=[Step('seed','1011',12,12)]
    elif 3*r<4:
        steps=finish(base(9*r/2,True))
    elif r<=2:
        steps=base(3*r)
    elif r<3:
        steps=finish(base(2*r),True)
    else:
        h=(r-3)//2
        s=r-2*h
        if s==3:
            steps=[Step('seed','1',2,4)]
            if h==0:
                steps.append(Step('zero','0',2,6))
            else:
                steps.append(Step('zeros','0'*(h+1),2,2*(3+2*h)))
        else:
            if s==4:
                steps=[Step('seed','12011',18,24)]
            elif s<4:
                steps=finish(base(3*s/2,True))
            else:
                steps=base(s)
            a=steps[-1]
            assert 3*a.ratio==s
            steps.append(Step('zeros','0'*(h+2),a.d,3*a.e+2*h*a.d))
    assert steps[-1].ratio==r
    return steps

def word(steps):
    return ''.join(a.digits for a in steps)

def show(r):
    steps=construct(r)
    w=''
    for a in steps:
        w+=a.digits
        print(a.name,len(w),a.ratio)
    print(w)
    print('d =',a.d)
    print('e =',a.e)
    return steps

def export():
    with open('target.csv','w',newline='') as f:
        out=csv.writer(f)
        out.writerow(['step','digits appended','length','d','e','ratio','interior'])
        w=''
        for a in construct(Q(531441,131072)):
            w+=a.digits
            out.writerow([a.name,a.digits,len(w),a.d,a.e,a.ratio,w])
    with open('ladder.csv','w',newline='') as f:
        out=csv.writer(f)
        out.writerow(['index','ratio','length','d','e','interior'])
        for j in range(31):
            r=2*Q(9,8)**j
            steps=construct(r)
            w=word(steps)
            out.writerow([j,r,len(w),steps[-1].d,steps[-1].e,w])
    for i in range(256,16*256+1):
        construct(Q(i,256))
    print('3841 grid checks passed. Wrote target.csv and ladder.csv.')

if __name__=='__main__':
    if len(sys.argv)==1:
        show(Q(531441,131072))
        export()
    else:
        for arg in sys.argv[1:]: show(Q(arg))
