"""Independent lower bounds by solving directly for coefficients of U."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'kj2'/'review'))
from witness import compose, equal, parent
from audit import divide, mul, power


def reflect(X, d):
    return bytes(c*(-1)**(d+i)%3 for i,c in enumerate(X))


def fit(X, Y, d, free):
    # At a visible index the nonzero multiplier d*X[0] is self-inverse.
    unit = bytearray([1])
    for i in range(1,len(X)):
        if (d+i)%3:
            v = compose(X[:i+1],d,unit)[i]
            unit.append((Y[i]-v)*X[0]*d%3)
        else:
            unit.append(free.get(i,0))
    return bytes(unit)


def expand(X, d, unit):
    # Verify independently of the Horner recurrence used during fitting.
    n = len(X)
    out = [0]*n
    p = power(unit,d,n)
    for i,c in enumerate(X):
        if c:
            for j in range(n-i):
                out[i+j] += c*p[j]
        p = mul(p,unit,n)
    return bytes(v%3 for v in out)


def ratio(rows,k):
    e,a = [bytes((k+i)*v%3 for i,v in enumerate(row)) for row in rows[1:]]
    return divide(e,a,len(e))


def check(w,z,k,limit,free):
    signs,P,hits,_,j1 = parent(w)
    target,Q,answers,_,j2 = parent(z)
    assert signs==target==(2,1,k) and {j1,j2}=={108,109}
    assert [d for d,_ in hits]!=[d for d,_ in answers]
    degrees = (2268+k,648+k,324+k)
    Q = [reflect(X,d) for X,d in zip(Q,degrees)]
    assert all(X[0]==Y[0] for X,Y in zip(P,Q))
    units = []
    for b in (1,2):
        unit = fit(P[b],Q[b],degrees[b],free)
        units.append(unit)
        print('fit','HEA'[b],'target sign -1 U',''.join(map(str,unit)))
        cuts = []
        for X,Y,d,name in zip(P,Q,degrees,'HEA'):
            Z = expand(X,d,unit)
            projected = bytes(v if (d+i)%3 else 0 for i,v in enumerate(Z))
            m = equal(projected,Y)
            cuts.append(k+m)
            if m<len(Y):
                print(name,'first mismatch',d+m,projected[m],Y[m])
        assert cuts==[k+108,324,limit] if b==1 else cuts==[k+108,limit,324]
        print('exclusive H E A',*cuts)
        T = expand(ratio(P,k),324,unit)
        S = ratio(Q,k)
        m = equal(T,S)
        assert m==limit-k
        print('e/a first mismatch',324+m,T[m],S[m])
    assert equal(*units)==limit-k
    if free:
        # The naive all-zero choice for unforced terms falls short.
        U = fit(P[1],Q[1],degrees[1],{})
        Z = expand(P[2],degrees[2],U)
        A = bytes(c if (k+i)%3 else 0 for i,c in enumerate(Z))
        assert k+equal(A,Q[2])==317
        print('all free terms zero, E full, A cut 317')


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Enable assertions')
    check('11122012211','22111012212',191,319,{7:1})
    check('012221012212','012222012211',190,316,{})
