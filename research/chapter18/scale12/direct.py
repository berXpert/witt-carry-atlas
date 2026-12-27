"""Cross-check the level-seven endpoint with integer ghosts."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path
from runpy import run_path
import sys

root = Path(__file__).resolve().parents[1]
api = run_path(str(root/'compose/check.py'))
load = run_path(str(root/'prefix/ties.py'))['load']


def scalar():
    # Delta_j is the cost introduced at position j by a unit.
    for j,n in enumerate([9,14,29]):
        for b in [1,-1]:
            def D(j,k):
                def term(m):
                    return Fraction(comb(m,k)*b**(m-k),m) if k<=m else 0
                return term(3**(j+1))-term(3**j)
            for i in range(1,n+1):
                cost = D(j+2,i)-(D(j,i//3) if not i%3 else 0)
                assert (i*cost).numerator%3==0
    print('differentiated scalar checks',2*(9+14+29))


def direct(driver):
    words = {''.join(t):1699 for t in product('12',repeat=11)}
    hist = Counter()
    sharp = []
    for w,(A,B) in load(driver,words):
        for a,b in product([1,2],repeat=2):
            x,z,C = api['refined'](A,B,243,a,b)
            k = C[0][0]+7290 if C else 11420
            hist[k] += 1 if z else 2
            if k == 11290:
                for c in (1,2):
                    s = (z-c)%3
                    if s:
                        sharp.append(w+str(a)+str(b)+str(c)+str(s))
    print('matching digits',sum(hist.values()),'last index',max(hist),'attained',len(sharp))
    print(sorted(hist.items()))
    assert max(hist)==11290 and len(sharp)==8
    jobs = {w[:-1]+b:11419 for w in sharp for b in '12'}
    for w,(A,B) in load(driver,jobs):
        x,s,C = api['raw'](A,B,2187)
        assert x and s and not any(A[:4374]) and not any(B[:8748])
        assert (C and C[0][0]==11290) if w in sharp else not C
        print(w,x,s,C[:1])


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    scalar()
    direct(sys.argv[1])
