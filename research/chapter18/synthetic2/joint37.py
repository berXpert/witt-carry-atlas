"""Projective evolution of the exact midpoint after the five-unit seed."""
from itertools import product
from runpy import run_path

pairs = list(product((1,2),repeat=2))
states = list(product(range(3),[(1,0),(0,1),(1,1),(2,1)]))


def index(l,z,x,y):
    return states.index((l*z%3,(x*y%3,1) if y else (1,0)))


def transfer():
    matrix=[]
    for z,(x,y) in states:
        row=[0]*12
        for p,q in pairs:
            w=(z-p)%3
            v=(y+p*x)%3
            u=((1+p)*x+q*w*v)%3
            if (u or v) and (1+q*w)%3:
                row[index(1,w,u,v)]+=1
        matrix.append(row)
    return matrix


def step(a,T):
    return [sum(x*y for x,y in zip(a,col)) for col in zip(*T)]


low=run_path('../mid36/low.py')
S=low['seeds']()
T=transfer()
for i,row in enumerate(T):
    print(i,states[i],*(j for j,c in enumerate(row) for _ in range(c)))
for l in (1,2):
    a=None
    frontier=[u for u,w in low['initial'](S,l,2)]
    cache={}
    for n in range(2,8):
        counts=[0]*12
        for (X,Y),v,u in frontier:
            if any(v) and any(u):
                counts[index(l,Y[0],*v)]+=1
        if a is None:
            a=counts
            print('seed',l,a)
        assert a==counts
        print(n,sum(a))
        a=step(a,T)
        if n<7:
            frontier=[low['advance'](u,p,cache) for u in frontier for p in pairs]

def primitive(rows):
    # A bit per endpoint at each exact length
    b=[1<<i for i in range(len(rows))]
    for k in range(1,201):
        def join(edges):
            v=0
            for i in edges:v|=b[i]
            return v
        b=[join(row) for row in rows]
        if min(b)==(1<<len(b))-1:return k
    raise AssertionError

print('base exponent',primitive([[j for j,v in enumerate(row) if v] for row in T]))
for l in (1,2):
    rows=[]
    for i,(z,v) in enumerate(states):
        for x,y in product(range(3),repeat=2):
            r=[]
            for pair in pairs:
                ((_,a),(w,b)),u,c=low['advance']((((l,x),(z*l%3,y)),v,(1,0)),pair,{})
                if any(u) and any(c):
                    r.append(9*index(l,w,*u)+3*a+b)
            assert [sum(k//9==j for k in r) for j in range(12)]==T[i]
            rows.append(r)
    print('width one',l,primitive(rows))

b=T
for k in range(199):b=[step(row,T) for row in b]
for label,fn in [('rho',lambda a:sum(step(a,T))),
                 ('z0',lambda a:sum(a[:4])),
                 ('z1',lambda a:sum(a[4:8])),
                 ('z2',lambda a:sum(a[8:]))]:
    scale=10**9
    lo=min(fn(a)*scale//sum(a) for a in b)
    hi=max((fn(a)*scale+sum(a)-1)//sum(a) for a in b)
    print(label,lo,hi)
    assert hi-lo==1

# Products of a row and a column bound the stationary base mass.
from fractions import Fraction
ratios=[]
for row,col in product(b,zip(*b)):
    mass=[a*c for a,c in zip(row,col)]
    ratios.append(Fraction(sum(mass[:4]),sum(mass)))
lo=int(scale*min(ratios))
hi=-(-scale*max(ratios)//1)
print('stationary z0',lo,hi)
assert hi-lo==1
