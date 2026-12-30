#!/usr/bin/env python3
"""Exact controls for the three-readout identity, not the actual Hahn solve."""
from collections import Counter
from itertools import product
from random import Random

def add(a,b):
    return sum((((a//3**i)%3+(b//3**i)%3)%3)*3**i for i in range(3))
def mul(a,b):
    c=[0]*5
    for i,j in product(range(3),repeat=2):
        c[i+j]=(c[i+j]+(a//3**i%3)*(b//3**j%3))%3
    for k in (4,3): # d^3=d+1
        c[k-3]=(c[k-3]+c[k])%3
        c[k-2]=(c[k-2]+c[k])%3
    return c[0]+3*c[1]+9*c[2]
def cube(a):
    return mul(mul(a,a),a)
def trace(a):
    t=add(add(a,cube(a)),cube(cube(a)))
    assert t in (0,1,2)
    return t
def neg(a): return mul(2,a)
def eadd(a,b): return (add(a[0],b[0]),add(a[1],b[1]))
def emul(a,b):
    return (add(mul(a[0],b[0]),neg(mul(a[1],b[1]))), add(mul(a[0],b[1]),mul(a[1],b[0])))
def ecube(a): return emul(emul(a,a),a)
def etrace(a):
    t=(0,0)
    for _ in range(6):
        t=eadd(t,a)
        a=ecube(a)
    assert t[1]==0 and t[0] in (0,1,2)
    return t[0]

V=range(27)
E=list(product(V,repeat=2))
assert len({add(cube(x),neg(x)) for x in V})==9
assert {add(cube(x),neg(x)) for x in V}=={x for x in V if trace(x)==0}
assert {eadd(ecube(x),(neg(x[0]),neg(x[1]))) for x in E}=={x for x in E if etrace(x)==0}
assert len({add(cube(x),x) for x in V})==27
assert {x for x in E if eadd(ecube(x),x)==(0,0)}=={(0,0),(0,1),(0,2)}
assert len({eadd(ecube(x),x) for x in E})==243

def individual(u,v,w,j):
    return (2*trace(add(add(u,mul(j,v)),mul(j*j%3,w))))%3
counts=Counter(tuple(individual(u,v,w,j) for j in range(3)) for u,v,w in product(V,repeat=3))
assert len(counts)==27 and set(counts.values())=={729}
pooled=sum(n for t,n in counts.items() if sum(t)%3==0)
false=sum(n for t,n in counts.items() if sum(t)%3==0 and any(t))
assert (pooled,false)==(6561,5832)
assert tuple(individual(0,9,0,j) for j in range(3))==(0,1,2)

# Synthetic series in sixth-grid exponent units. Sparse polynomial arithmetic
# independent of the actual Newton solver; exact finite field coefficients.
def padd(*ps):
    out={}
    for p in ps:
        for e,c in p.items():
            out[e]=add(out.get(e,0),c)
    return {e:c for e,c in out.items() if c}
def pmul(a,b):
    out={}
    for e,c in a.items():
        for f,d in b.items():
            out[e+f]=add(out.get(e+f,0),mul(c,d))
    return {e:c for e,c in out.items() if c}
def scale(p,c):
    return {e:mul(v,c) for e,v in p.items() if mul(v,c)}
def shift(p,h):
    return {e+h:c for e,c in p.items()}
def p3(p): return {3*e:cube(c) for e,c in p.items()}
def coeff(p,h): return p.get(h,0)
D=3032*6
h=116*6
rng=Random(20261230)
for _ in range(256):
    r={464:rng.randrange(1,27), 700:rng.randrange(1,27)}
    p0={D:rng.randrange(1,27)}
    p1={D-h:rng.randrange(1,27),D-464:rng.randrange(1,27)}
    p2={D-2*h:rng.randrange(1,27),D-h-464:rng.randrange(1,27),D-928:rng.randrange(1,27)}
    relation=padd(p3(r),scale(shift(r,2*h),2))
    U=coeff(padd(p0,pmul(p1,r),pmul(p2,pmul(r,r))),D)
    V_=coeff(padd(p1,scale(pmul(p2,r),2)),D-h)
    W=coeff(p2,D-2*h)
    for j in range(3):
        rj=padd(r,{h:j})
        assert padd(p3(rj),scale(shift(rj,2*h),2))==relation
        actual=coeff(padd(p0,pmul(p1,rj),pmul(p2,pmul(rj,rj))),D)
        predicted=add(add(U,mul(j,V_)),mul(j*j%3,W))
        assert actual==predicted
print("F27 and F729 trace kernels verified; pooled pass",pooled,"false reassurance",false,"series translations",768)
