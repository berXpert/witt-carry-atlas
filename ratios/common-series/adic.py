"""Limit series and inverse for the 121 block families. Run next to check.py."""
from argparse import ArgumentParser

import check as ghost
from check import mul, pw, minus, lead
from period import transport

# Work in u=t^27. Positions 0,...,519 cover through t^14039.
N = 520


def inv(a):
    """Reciprocate a unit of constant coefficient one."""
    assert a[0] == 1
    b = [1]
    for i in range(1, len(a)):
        b.append(-sum(a[j]*b[i-j] for j in range(1,i+1)) % 3)
    return b


def units(anchor):
    w = '1210' + '10'*anchor
    m = 6 << anchor
    x = ghost.unit(w,m,N)
    h = ghost.unit(w+'110',8*m-12,N)
    return x, mul(h,inv(pw(x,8)))


def bases(anchor):
    """Return S and the three H_r=G_r^54, the latter in the variable u."""
    assert 12+(3 << anchor) >= N
    x, K = units(anchor)
    seed, K1 = units(1)
    S = mul(seed,K1)
    # All unit powers modulo t^520 factor through exponents modulo 729.
    C = pw(x,pow(1 << (anchor-1), -1, 729))
    common = mul(C,inv(S))
    hs = []
    for r in range(3):
        y = K[:]
        y[12] = (y[12] + anchor-r) % 3
        G = mul(common,y)
        assert G[:15] == [1]+[0]*11+[(2-r)%3,0,r]
        hs.append(pw(G,2))  # square, then Frobenius is the substitution u=t^27
    return S, hs


def label(a, family):
    assert a % 3 and family in ('E', 'F')
    return ((a*a-1)//3 + (2 if family=='E' else 0)) % 3


def encode(hs, a, family):
    return pw(hs[label(a, family)], a % 81)


def sparse(y):
    # Indices in u=t^27. Only five coefficients are read.
    d = 14 if y[12]==0 else 12
    return [y[12],y[14]]+[y[d*3**i] for i in range(1,4)]


def decode(hs, coeffs):
    """Input is a candidate five-coefficient sample. Membership is assumed."""
    alpha, beta, *rest = coeffs
    a = (alpha+beta)%3
    assert a and len(rest)==3
    r = -beta*a % 3
    H = hs[r]
    d = 14 if r==2 else 12
    for m,c in enumerate(rest,1):
        idx = d*3**m
        digit = (c-pw(H[:idx+1],a)[idx])*H[d] % 3
        a += digit*3**m
    options = [f for f in 'EF' if label(a,f)==r]
    if len(options)!=1:
        raise ValueError('sample is outside the two families')
    f = options[0]
    q = ((18 if f=='E' else 16) - (1 if f=='E' else 4)*pow(a,-1,81)) % 81
    return f,a,q


def check_limits(hs):
    assert len({tuple(H) for H in hs}) == 3
    seen = {}
    for f in 'EF':
        for k in range(54):
            a = pow(2,k + (0 if f=='F' else -1),81)
            q = ((18 if f=='E' else 16) - (1 if f=='E' else 4)*pow(a,-1,81))%81
            y = encode(hs,a,f)
            c = tuple(sparse(y))
            assert c not in seen and decode(hs,c)==(f,a,q)
            assert label(a,f)==(k+(f=='E'))%3
            # Reconstruct the index class from the recovered exponent.
            branch,bvalue,_ = decode(hs,c)
            target = (bvalue*(2 if branch=='E' else 1))%81
            assert [i for i in range(54) if pow(2,i,81)==target]==[k]
            seen[c] = (f,k,q)
    for q in range(81):
        actual = sorted(f for f,k,z in seen.values() if z==q)
        expected = {0:['F'],1:['E'],2:['E','F']}[q%3]
        assert actual == expected
    print('108 distinct five-coefficient samples, all inverted correctly.')
    print('Every q mod 81 occurs. 27 residues have both families.')
    E = encode(hs,1,'E')
    F = encode(hs,-4,'F')
    assert mul(pw(E,4),F)==[1]+[0]*(N-1)
    for y in (E,F):
        c = sparse(y)
        print('q=17:',c,'->',decode(hs,c))
    # First difference if a changes by a multiple of 9 in a fixed family.
    tests = 0
    for f in 'EF':
        for a in range(1,81):
            if a%3==0:
                continue
            for step,scale in [(9,9),(27,27)]:
                D = 14 if label(a,f)==2 else 12
                assert lead(minus(encode(hs,a+step,f),encode(hs,a,f)))[0]==D*scale
                tests+=1
    print(tests,'same-family distance checks.')


def stretch(x,n,factor):
    z = [0]*n
    z[::factor] = x[:len(z[::factor])]
    return z


def check_words(S,hs,limit):
    """Cross-multiply before comparing the raw error with the limiting value."""
    print('family k actual_degree sign expected_degree')
    for k in range(1,limit+1):
        ell = 1 << (k-1)
        m = 12*ell
        n = min(27*N,28*m+400)
        for v,f in enumerate('EF',1):
            p = (18 if v==1 else 16)*ell-v
            w = '1210'+'10'*k+('1222011' if v==1 else '1101011')
            a,b = ghost.raw(w,72*p+n-1,2)
            assert lead(a)==(54*m,-1) and lead(b)==(72*p,-1)
            A = [-c%3 for c in a[54*m:54*m+n]]
            B = [-c%3 for c in b[72*p:72*p+(n+8)//9]]
            numerator = stretch(pw(B,ell),n,9)
            unit = pw(A,p)
            def error(y):
                factor = mul(pw(S,2*ell*v),y)
                return lead(minus(numerator,mul(unit,stretch(factor,n,27))))
            d,c = error(encode(hs,ell*v,f))
            L = transport(k,f)
            assert c and d==L,(k,f,d,c,L)
            print(f,k,d,c,L)
            if k==4 and f=='F':
                assert error(encode(hs,2**10,'F'))[0]==2970
                print('F4 vs limiting F10: 2970')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    ap = ArgumentParser(description=__doc__)
    ap.add_argument('--driver',default='./ghost')
    ap.add_argument('--words',type=int,choices=range(8),default=3)
    ghost.args = ap.parse_args()
    S,hs = bases(8)
    assert (S,hs)==bases(9)
    print('Two anchors agree through degree 14039 after Frobenius.')
    check_limits(hs)
    check_words(S,hs,ghost.args.words)
