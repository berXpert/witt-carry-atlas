"""Scalar thresholds, histogram comparison and direct endpoint controls."""
from ast import literal_eval
from fractions import Fraction
from math import comb
from pathlib import Path
from runpy import run_path
import sys

here=Path(__file__).resolve().parent
load=run_path(str(here.parent/'prefix/ties.py'))['load']
power=run_path(str(here.parent/'arcs/check.py'))['power']
raw=run_path(str(here.parent/'compose/check.py'))['raw']


def scalar():
    for b in (1,-1):
        for j,end in enumerate((12,24,36)):
            def D(j,i):
                def term(n):
                    return Fraction(comb(n,i)*b**(n-i),n) if i<=n else 0
                return term(3**(j+1))-term(3**j)
            deriv = {}
            for i in range(1,end+1):
                v = D(j+2,i)-(D(j,i//3) if not i%3 else 0)
                if (j,i)==(0,9):
                    assert (v+Fraction(1,3)).numerator%3==0
                if j==2 or (j==1 and i<21) or (j==0 and i<9):
                    assert (v+int((j,i)==(2,27))).numerator%3==0
                if (j,i)==(0,10):
                    assert (v+b).numerator%3==0
                if (j,i)==(1,21):
                    assert (v+1).numerator%3==0
                y=i*v
                assert y.denominator%3
                if y.numerator%3:
                    deriv[i]=(y.numerator*y.denominator)%3
            assert deriv==({10:-b%3,11:1,12:-b%3} if j==0 else {})
            print('sign',b,'cost',j,'through',end,'surviving',deriv)


def verify(driver):
    lines = (here/'reduced.txt').read_text().splitlines()
    control = literal_eval((here/'units.txt').read_text().splitlines()[1])
    for count in (1,403):
        size=43776*count
        k=lines.index('count '+str(size))
        table = [tuple(map(int,line.split())) for line in lines[8:k] if not line.startswith('count ')]
        if count==1:
            assert table==control
        else:
            table=table[len(control):]
        assert sum(x for _,x in table)==size
        assert table[-1][0]==33862
        print('matching histories',size,'maximum',table[-1])
    sharp=lines[:8]
    jobs={w[:13]:4702 for w in sharp}
    assert len(jobs)==4
    for w,(X,W) in load(driver,jobs):
        P=power(X[1458:],2,3)
        assert next((i,x)for i,x in enumerate(P)if x and i%3)==(811,1)
        assert next((i,x)for i,x in enumerate(W[2916:])if x)==(975,2)
        assert not any(x for i,x in enumerate(W[2916:]) if i%3)
        print(w,'P noncube 811, W first 975, W noncube absent')
    for w,(A,B) in load(driver,{w[:-1]+b:33862 for w in sharp for b in '12'}):
        x,s,C=raw(A,B,6561)
        assert x and s and not any(A[:13122]) and not any(B[:26244])
        assert (w in sharp)==(int(w[-1])==s)
        assert [i for i,_ in C]==([33862] if w in sharp else [])
        print(w,x,s,C)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    scalar()
    verify(sys.argv[1])
