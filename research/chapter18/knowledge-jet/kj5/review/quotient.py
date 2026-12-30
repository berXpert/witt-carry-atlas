"""Tangent comparison of a projected E jet and the ordinary derivative quotient."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'kj3'/'review'))
from check import compose, equal, expand, fit, parent, ratio
from audit import mul


def unit_for(seed,n):
    # Each elementary factor acts on the right of the accumulated tU.
    U = b'\1'+bytes(n-1)
    for i,c in enumerate(map(int,seed),1):
        if c:
            U = compose(U,1,b'\1'+bytes(i-1)+bytes([c]))
    return U


def compare(w,z,k,seed,expected):
    labels,P,hits,_,_ = parent(w)
    target,Q,answers,_,_ = parent(z)
    assert labels==target and labels[2]==k and P[1][0]==Q[1][0]
    assert [d for d,_ in hits]!=[d for d,_ in answers]
    n = 324-k
    if seed is None:
        U = fit(P[1],Q[1],648+k,{1:2})
    else:
        U = unit_for(seed,n)
    assert len(U)==n and U[0]==1
    print('seed',seed if seed is not None else 'fit E', 'unit',''.join(map(str,U)))

    # Composition by monomial expansion. Project only the E component.
    source = expand(P[1],648+k,U)
    E = bytes(c if (i+k)%3 else 0 for i,c in enumerate(source))
    T = expand(ratio(P,k),324,U)
    S = ratio(Q,k)
    m,r = equal(E,Q[1]),equal(T,S)
    print('matched E and quotient lengths',m,r,'available',n)
    assert (m,r)==expected
    if m<n:
        print('first E mismatch',648+k+m,E[m],Q[1][m])
    if r<n:
        print('first quotient mismatch',324+r,T[r],S[r])

    # Differentiate the substituted E and A, then cross-multiply instead
    # of dividing. This checks the quotient through the entire window.
    a_source = expand(P[2],324+k,U)
    def derivative(X):
        return bytes((k+i)*c%3 for i,c in enumerate(X))
    e,a = derivative(source),derivative(a_source)
    assert mul(a,T,n)==e
    assert equal(mul(e,derivative(Q[2]),n),mul(a,derivative(Q[1]),n))==r


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    compare('011111012212','011122012211',191,None,(133,119))
    compare('12111012212','12111012211',188,'00012',(5,122))
    compare('21121012212','021121012211',190,'002010022220111201',(3,134))
    compare('011111012212','011122012211',191,'2120222101121221',(3,133))
    print('additional controls by sign and E head')
    compare('12111021121','12111021122',188,'00011',(5,122))
    compare('012221021121','012222021122',190,'0210',(3,128))
    compare('11111021121','11122021122',191,'122',(2,121))
    compare('22122012212','22111012211',191,'221',(2,121))
    compare('022111021121','022222021122',191,'0200021210112221',(3,133))
