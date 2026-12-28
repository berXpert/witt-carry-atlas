"""Uniform control law for m=4, including perturbations of the high start."""
from itertools import product
from runpy import run_path

lib = run_path('../cost34/linear.py')
blocks, low, undo, C = (lib[k] for k in ('blocks','low','undo','C'))


def words(l):
    k, table = low(l)
    assert k == 9
    for z in range(3):
        final = ((3-z,1),) if z else ()
        for a,b,c,d,e in product(range(3),repeat=5):
            # Representatives before the final single pair.
            target = ((l,a,b,0),(0,c,d,e))
            suffix = C*((1+l*c)%3)
            shape = blocks([0])+C+blocks([0,0])+suffix
            pad = ((1,1),)*(42-k-len(shape)-len(final))
            prefix = table[undo(target,pad+shape)] + pad
            for i,j,h in product(range(3),repeat=3):
                yield prefix+blocks([i])+C+blocks([j,h])+suffix+final


def outputs(l, word):
    # Direct action. At degree four the two highest input coefficients
    # move linearly by a shear, independently of the low coefficients.
    X,Y = [l,0,0,0,0], [3-l,0,0,0,0]
    shear = 0
    for p,q in word:
        shear += p*l
        Y = [(b+p*l*a)%3 for a,b in zip(X,Y)]
        Y[0] = (Y[0]+p)%3
        z = Y[0]
        X = [l]+[(X[i]+p*l*X[i-1]+q*z*(Y[i-1]+z*(i==1)))%3
                 for i in range(1,5)]
    for a,b in product(range(3),repeat=2):
        yield (*X[1:4],(X[4]+a)%3,*Y[:4],(Y[4]+b+shear*a)%3)


if __name__ == '__main__':
    for sign in (1,2):
        seen = [set() for _ in range(9)]
        for n,w in enumerate(words(sign),1):
            assert len(w)==42
            for group,y in zip(seen,outputs(sign,w)):
                group.add(y)
        assert n==19683 and all(len(group)==n for group in seen)
        print(sign,n,'distinct targets from each of nine starts')
