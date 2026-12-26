"""Finite checks for the original question list. Leading zeros included."""
from itertools import product
from fractions import Fraction
from pathlib import Path
import sys
R=Path(sys.argv[1])
A={'':(1,2)}
def scale(w):
    if not w:return 2
    d,e=A[w]
    if w[-1]=='0':return 2*min(A[w[:-1]])
    return min(2*d,e)
print('n words descents prior-descents-tested min-gap max-zero-rise max-d/e-descent')
for n in range(1,13):
    count=prev=0
    gap=10**9
    rise=ratio=Fraction(0)
    with (R/f'atlas{n}').open() as f:
        for t,l in zip(product('012',repeat=n),f,strict=True):
            w=''.join(t)
            d,e,p,q=map(int,l.split())
            A[w]=d,e
            a,b=A[w[:-1]]
            if w[-1]=='0':
                if a>b:
                    prev+=1
                    assert (d,e)==(b,a+2*b)
                if a==b and n>=2 and w[-2]!='0':
                    rise=max(rise,Fraction(d,a))
                    assert 3*d<4*a
            if d>e:
                count+=1
                assert w[-3:] in ('011','022') and w[:-3] and w[-4]!='0'
                x,y=A[w[:-3]]
                assert y==2*x and 2*d<3*e
                ratio=max(ratio,Fraction(d,e))
            assert e>=2*d or e%6==0
            assert d not in {3,9,27,81,243,729,2187,6561,19683,59049,177147,531441,1594323}
            if n>=3:
                assert '0' in w[-3:] or d<e
                gap=min(gap,9*scale(w[:-3])-2*d)
                assert gap>=6
    print(n,3**n,count,prev,gap if n>=3 else '-',rise,ratio)
