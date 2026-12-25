"""Seed and cutoff certificates for the 0a propagation law. Python 3.10+."""
from functools import cache
from fractions import Fraction
from math import comb
from pathlib import Path
from runpy import run_path

F=run_path(str(Path(__file__).resolve().parents[1]/'families'/'check.py'))
neg, rows, order, square = (F[k] for k in ('neg','rows','order','square'))
seeds=['1222111','1222211']+[w for w in F['SEEDS'] if not w.endswith('101')]

def cut(j):
    return (9,21,27)[j%3]*9**(j//3)

@cache
def depth(w):
    return order(next(rows(len(w),500,{w}))[1])

def limit(w,j):
    n=len(w)
    terms=[min(cut(n+j),3**(n+j+1))]
    for i,b in enumerate(w):
        k=n-i-1+j
        terms.append((cut(k) if b!='0' else 3**(k+1))*depth(w[:i]))
    return min(terms)

def delta():
    # D2 - D0(X^3) for +1. For -1 each coefficient gains (-1)^(k+1).
    for k in range(1,12):
        q=Fraction(comb(27,k),27)-Fraction(comb(9,k),9)-{6:1,9:Fraction(1,3)}.get(k,0)
        rem=q-{9:Fraction(520757,3),10:-1,11:-1}.get(k,0)
        assert rem.numerator%3==0
    assert (520757+1)%9==0
    for j in range(3):
        assert cut(j+2)>=3*cut(j)

def certify(w):
    _,a,b=next(rows(len(w),500,{w}))
    d=order(a)
    assert order(b)==2*d
    x=square(a,500)
    p,m=[order([(v+c*u)%3 for v,u in zip(b,x)]) for c in (-1,1)]
    fast='1' if p<m else '2'
    m=max(p,m)
    L=[limit(w,i) for i in range(3)]
    assert 2*d<m<3*d and L[0]>m+2*d and L[1]>=8*d and L[2]>=12*d
    return d,m,fast,L

def main():
    delta()
    for w in seeds:
        d,m,a,L=certify(w)
        e,k,b,H=certify(neg(w))
        assert e==d and a!=b
        print(w,d,m,k,k-m,a,L,H,flush=True)
    # The two excluded seeds are already first iterates.
    assert {w for w in F['SEEDS'] if w not in seeds}=={w+'01' for w in seeds[:2]}
    assert limit('10122',0)==54

if __name__=='__main__':
    main()
