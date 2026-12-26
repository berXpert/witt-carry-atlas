"""The five reverse coefficients and the fixed scalar repairs."""
from itertools import product
from math import comb
from pathlib import Path
from runpy import run_path
import sys

rank=run_path(str(Path(__file__).resolve().parents[1]/'late/check.py'))['rank']


def mul(a,b):
    return [sum(a[i]*b[k-i] for i in range(k+1))%3 for k in range(5)]


def base(x,y):
    # Full reverse coordinates through m=3, integer lifts, no reductions.
    from collections import Counter
    def cube(f):
        z=Counter()
        for i,j,k in product(f,repeat=3):
            z[i+j+k]+=f[i]*f[j]*f[k]
        return z
    terms=[]
    for m,digit in enumerate([x,y,0],1):
        terms=[cube(v) for v in terms]
        D=3**m
        row={}
        for i in range(1,D):
            z=-sum(3**(k+1)*f[i] for k,f in enumerate(terms))-comb(D,i)
            assert z%D==0
            row[i]=z//D
        row[D]=digit
        terms.append(row)
    # Recompute R2 from its small defining equation, since terms now hold cubes.
    h=cube({1:-1,2:-1,3:x})
    return [((-comb(9,i)-3*h[i])//9)%3 for i in range(1,9)]+[y], [row[i]%3 for i in range(1,27)]


def recurrence():
    q2,q3=base(0,0)
    assert q2[:5]==q3[:5]==[2,2,0,2,2]
    W=[1,2,1,2,0]
    assert mul(q2[:5],q2[:5])==[1,2,1,2,1]
    for x,y in product(range(3),repeat=2):
        u,v=base(x,y)
        assert u[:4]==q2[:4] and v[:6]==q3[:6]
        assert (u[4]-q2[4])%3==-x%3
        z=[(v[k]-q3[k])%3 for k in range(6,11)]
        assert z==[x,x,(-x*x)%3,0,(x*x-x-y)%3]
        initial=z
        for n in range(2,20):
            assert z[4]==(-1)**n*((comb(n,4)-n+1)*x+n*n*x*x-y)%3
            z=[-a%3 for a in mul(W,z)]
        assert z==initial


def verify(n):
    t=[bytes(map(int,l)) for l in Path(sys.argv[1]+str(n)).read_text().splitlines()]
    assert len(t)==3**n
    for i,row in enumerate(t):
        x,y=i//3**(n-1),i//3**(n-2)%3
        assert (row[1]-t[0][1])%3==(-1)**n*((comb(n,4)-n+1)*x+n*n*x*x-y)%3
        assert (row[-1]-t[i-i%3][-1])%3==(-i)%3
    g=bytes(r[-1] for r in t)
    a=(n-1)//2
    for j in sorted({a,n-1-a}):
        N=3**j
        width=3**(n-j)
        W=[bytes([1])*N]+[bytes((v-w)%3 for v,w in zip(g[k::width],g[::width]))
                          for k in range(3,width,3)]
        bad=0
        for A,B,C in product(range(3),repeat=3):
            h=bytes((v+A*x+B*x*x+C*y)%3 for i,v in enumerate(g[::width])
                    for x,y in [(i*3//N,i*9//N%3)])
            fail=(n==3 and (A+B)%3==1) or (n==7 and not B)
            assert rank(W+[h])==min(N,width//3+1)-int(fail)
            bad+=fail
        print(n,j,rank(W),bad)
    if n==7:
        u=list(map(int,'200112212200221112101021111'))
        assert all(sum(u[i]*g[i*81+y] for i in range(27))%3==0 for y in range(81))
        assert [sum(u[i:i+9])%3 for i in range(0,27,9)]==[2,2,2]
        assert sum(z*(i//3%3) for i,z in enumerate(u))%3==0
    for h in [bytes((r[-1]+r[1])%3 for r in t),
              bytes((v+int(i<3**(n-1)))%3 for i,v in enumerate(g))]:
        for j in range(1,n):
            width=3**(n-j)
            assert rank(h[k:k+width] for k in range(0,len(h),width))==min(3**j,1+width//3)


if __name__=='__main__':
    recurrence()
    for n in range(3,11):
        verify(n)
