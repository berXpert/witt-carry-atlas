"""The 68 pure shifts, by digit sums first and by the signed bridge second."""
from collections import Counter
from itertools import product
from pathlib import Path
import sys

chapter = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(chapter/'fourth'))
import derive
from check import add, beta, cube, formal, identity, power, seeds, sum_terms


def scan(w):
    b = g = int(w[3])
    h = total = 0
    for p,q in zip(map(int,w[4::2]),map(int,w[5::2])):
        g = (g-p)%3
        h = (h-b*g*(p-q*g*g))%3
        total += g*q
    return b,g,h,total%3


def select(w):
    b,g,_,total = scan(w)
    return b == g == 2 and total == 0


def main(root):
    tails = [''.join(t) for t in product('12',repeat=9)]
    words = {s+t for s in ('120','210') for t in tails}
    eligible = {w for w in words if beta(w)==2}
    predicted = {w for w in words if select(w)}
    assert len(eligible)==352 and len(predicted)==68
    print('eligible',len(eligible),'pure',len(predicted))
    for s in ('120','210'):
        per_p = Counter(w[4::2] for w in predicted if w.startswith(s))
        print(s,sorted(per_p.items()))
        assert sum(per_p.values())==34

    # Check the normalized initial expansions by integer ghosts.
    for w in ('1201','1202','2101','2102'):
        A,B = derive.ghost(w,20)
        Z = add(20,(1,B),(-beta(w),power(A,2,20)))
        alpha,sigma = -int(w[3])%3,-int(w[0])%3
        assert add(10,(1,A)) == ({8:alpha,9:alpha} if w[0]=='1' else {8:alpha})
        assert Z == {18:sigma}

    derive.K = 80595
    new = sum_terms(165,(1,formal(1,'211211')),(-1,formal(1,'221121')))
    old = cube(identity(2,1))
    exact = set()
    checked = set()
    for w,A,B in seeds(root,12):
        if w not in eligible:
            continue
        checked.add(w)
        b,g,h,total = scan(w)
        assert g==2
        if b==2:
            assert h==(1-total)%3
        alpha,sigma = -b%3,-int(w[0])%3
        lam = alpha if w[0]=='1' else 0
        Z = add(2592,(1,B),(-g,power(A,2,2592)))
        assert add(730,(1,A))==add(730,(1,{648:alpha,729:lam}))
        assert add(1540,(1,Z))==add(1540,(1,{1458:sigma,1512:h,1539:alpha*lam*h}))
        R = sum_terms(497,(1,derive.pullback(w+'11',new,648)),(1,old))
        residual = derive.evaluate(R,A,Z,648,(1944,2592))
        assert residual.get(80190,0)==sigma*(h-1)%3
        assert residual.get(80352,0)==(1-alpha)*h%3
        if residual=={78732:2}:
            exact.add(w)
    assert checked==eligible and exact==predicted
    print('all 352 residuals agree with the digit test for a pure shift')


if __name__=='__main__':
    main(Path(sys.argv[1]))
