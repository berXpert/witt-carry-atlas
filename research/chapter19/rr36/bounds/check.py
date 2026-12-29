"""RR36: glue the RR35 site normalization to a grid automorphism."""
from collections import Counter
from functools import lru_cache
from itertools import product
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B check.py directory-of-cuts')
root = Path(__file__).resolve().parents[2]
ops = run_path(str(root/'rr28/ops.py'))
rows = ops['load'](Path(sys.argv[1])/'45.txt',708)
O,E,M = ([p for p in rows if ops['small_chart'](p)==k] for k in 'OEM')
small = [[(E+M)[int(n)] for n in line.split()]
         for line in (root/'rr29/review/shifted.txt').read_text().splitlines()]


@lru_cache(None)
def frame(p,i):
    # 21 U, 21 V and Z to (Z,Xg,Delta,V6..V45,X,S,W,23 adjusted defects).
    U,V = p[:21],p[21:42]
    x,X,S,W = U[0],U[4],V[4],V[5]
    defects = [U[1]+x,U[2]-x,U[3],V[0]-x,V[1],V[2]-x,V[3],V[6]+x]
    images = [X,0,0,S-X,-X,-X,X,X]
    rhs = {8:x,11:-V[7],14:-V[8]-x,17:-V[9],20:-V[10]}
    for k in range(6,21):
        defects.append(U[k]+V[k]-rhs.get(k,0))
        images.append({8:-X,14:X-i*(X+S)}.get(k,0))
    if x and p[42]:
        assert [c%3 for c in defects]==[c for j,c in enumerate(ops['restrictions'](p[:42])[:-1])
                                          if j not in (3,8,9)]
    tail = [a-b for a,b in zip(defects,images)]
    return tuple(y%3 for y in [p[42],x-X,U[5]-V[7],*V[7:],X,S,W,*tail])


def change(p,sig,J,K,B,i,u):
    z = list(p)
    o,e = p[4],-p[17]-p[18]
    z[2] *= sig
    z[7] += J*o
    z[10] = u*p[10]+(u-1+u*B)*o-2*u*i*e
    z[13] += K*o
    z[16] *= u
    z[17] += (u-1)*e
    z[18] += (u-1)*e
    z[19] *= sig
    return tuple(y%3 for y in z)


@lru_cache(None)
def sites(sig,J,K,A,B,C,i):
    selected = small[i]+[p for p in O if p[0]*p[26]%3==sig or (
        p[11]==J*p[0]%3 and p[17]==K*p[0]%3 and
        (p[20]==A*p[0]%3 or (p[20]==C*p[0]%3 and p[14]==B*p[0]%3)))]
    return frozenset(p+(1,) for p in selected)


def readings(p,sig):
    x,t,s,w = p[0],p[20],p[21],p[26]
    return tuple(t**j*y%3 for j in (1,2) for y in (x,-s-x,w-sig*x))


def pull(g,sig,u):
    out = []
    for j,(a,b,c) in enumerate((g[:3],g[3:]),1):
        out.extend((u**j*y)%3 for y in (a+(u-1)*b,u*b,sig*c-(u-1)*b))
    return tuple(out)


axes = [tuple(int(k==j) for k in range(43)) for j in range(43)]
for i in range(3):
    basis = {}
    for axis in axes:
        r = frame(axis,i)
        assert len(r)==43 and ops['insert'](basis,ops['pack'](r))
print('invertible frames',3,'variables',43)
seen,counts = set(),Counter()
for sig in (1,2):
    for J,K,A,B,C,i in product(range(3),repeat=6):
        if A==C:
            continue
        u = A or C
        forward = sig,J,K,B,i,u
        inverse = sig,-J,-K,-u*B,-i,u
        for axis in axes:
            z = change(axis,*forward)
            assert change(z,*inverse)==axis
            assert z[:3]==(axis[0],axis[1],sig*axis[2]%3)
            if not any(axis[17:]):
                assert not any(z[17:])
        source = sites(sig,J,K,A,B,C,i)
        assert len(source)==184 and source not in seen
        seen.add(source)
        target = sites(1,0,0,u*A%3,0,u*C%3,0)
        framed = [frame(p,i) for p in source]
        assert all(not p[1] and not any(p[20:]) for p in framed)
        assert {(change(frame(p,i),*forward),pull(readings(p,sig),sig,u)) for p in source}=={
            (frame(p,0),readings(p,1)) for p in target}
        n = sum(p[20]==0 for p in source)
        assert (u*A%3,u*C%3)=={64:(1,2),66:(1,0),70:(0,1)}[n]
        counts[n]+=1
assert counts=={64:324,66:324,70:324}
for n in sorted(counts):
    print('parents',n,'grid-preserving lifts',counts[n])
