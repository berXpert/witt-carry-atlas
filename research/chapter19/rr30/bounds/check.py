"""RR30. Module structure of the parent-to-O and unshifted slice kernels."""
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B check.py directory-of-cuts')
ops = run_path(str(Path(__file__).resolve().parents[2]/'rr28/ops.py'))
load,chart,pack,times,insert,plus,filtration = (
    ops[k] for k in ('load','small_chart','pack','multiply','insert','plus','filtration'))


def verify(c,n):
    R = load(Path(sys.argv[1])/f'{c}.txt',n)
    m = 6+c//3
    assert all(len(p)==2*m for p in R)
    O = [p for p in R if chart(p)=='O']
    table = list(filtration(R))
    other = list(filtration(O))
    assert len(table[-1][1])==len(R)
    assert len(other[-1][1])==len(O)
    delta = [len(C)-len(K)-len(A)+len(B) for (C,K),(A,B) in zip(table,other)]
    assert delta==[0,2,4,3,1]+[0]*6

    def col(f):
        return pack(f(p)%3 for p in reversed(R))

    def rank(d,words):
        C,K = table[d]
        space = K.copy()
        for w in words:
            assert not insert(C.copy(),w)
            insert(space,w)
        return len(space)-len(K)

    z = col(lambda p:1)
    jets = [col(lambda p:p[i]) for i in range(2*m)]
    X,Y,v = jets[5],jets[8],jets[14]
    assert rank(2,[z])==rank(3,[v])==0  # Z² and v³ in affine evaluations
    assert rank(1,[jets[m+5]])==0
    for s in (1,2):
        def L(p):
            return (p[5]+p[m+5]+2*s*p[8])%3
        # Vanishes literally on the split zero slice and modulo grid on O.
        assert all(not L(p) for p in R if chart(p) in ('E','M')
                   or (chart(p)=='O' and p[0]*p[m+5]%3==s))
        assert not insert(other[1][1].copy(),pack(L(p) for p in reversed(O)))
    for g in (X,Y):
        assert rank(2,[times(g,f) for i,f in enumerate(jets)
                       if i not in (14,m+14)]+[times(g,plus(v,jets[m+14]))])==0

    def basis(g):
        vg = times(v,g)
        vvg = times(v,vg)
        # Multiplication by Z changes the homogeneous degree only.
        return [[g],[g,vg],[vg,vvg],[vvg]]

    A,B = basis(X),basis(Y)
    assert rank(3,[A[2][1]])==0
    assert [rank(d,a+b) for d,(a,b) in enumerate(zip(A,B),1)]==delta[1:5]
    for g in (plus(X,Y),plus(X,Y[::-1])):
        assert [rank(d,words) for d,words in enumerate(basis(g),1)]==[1,2,2,1]
    print(c,'parent-to-O dimensions',*delta[1:5])
    print(c,'both principal dimensions 1 2 2 1, jet action and cubic relation verified')


verify(33,132)
verify(42,276)
