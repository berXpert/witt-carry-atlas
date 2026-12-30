"""Replay the contact39 common-parameter cancellation using raw Witt ghosts.

No saved coefficient tables and no contact39 ratio routines are used.
Polynomials are sparse F_3 dictionaries with exclusive precision.
"""
from itertools import product
from subprocess import check_output
from sys import argv

P = 3
WIDTH = 134

def add(a, b, sign=1):
    out = dict(a)
    for k, v in b.items():
        out[k] = (out.get(k, 0) + sign * v) % P
    return {k: v for k, v in out.items() if v}

def mul(a, b, cap):
    out = {}
    for i, x in a.items():
        for j, y in b.items():
            if i+j < cap:
                out[i+j] = (out.get(i+j, 0) + x*y) % P
    return {k: v for k, v in out.items() if v}

def power(a, n, cap):
    out = {0: 1}
    while n:
        if n & 1:
            out = mul(out, a, cap)
        n //= 2
        if n:
            a = mul(a, a, cap)
    return out

def shift(a, n, cap):
    return {k+n: v for k,v in a.items() if 0 <= k+n < cap}

def deriv(a):
    return {k-1: k*v % P for k,v in a.items() if k*v % P}

def ratio(a,b,width):
    m,n = min(a),min(b)
    a,b = shift(a,-m,width),shift(b,-n,width)
    out = {}
    for k in range(width):
        v = ((a.get(k,0) - sum(b.get(k-i,0)*x for i,x in out.items())) * b[0]) % P
        if v:
            out[k] = v
    return m-n,out

def parse(s):
    return {k:int(v) for k,v in enumerate(s) if v != '0'}

def first(a,cap):
    return (min(a),a[min(a)]) if a else (f'>={cap}',0)

def raw_word(w):
    A,B = map(parse,check_output([argv[1]],input=f'{w} 971\n',text=True).split())
    b,a,_,p,_ = map(int,w[-5:])
    s = (b-a-p)%P
    assert s == 1
    E = add({i:s*v%P for i,v in B.items()},power(A,2,972),-1)
    H = add(mul(power(A,5,2592),B,2592),power(E,3,2592))
    # Respect Chapter 39's A, E and H source cuts.
    return deriv(H),deriv(E),deriv({k:v for k,v in A.items() if k<648})

def measure(h,e,a,width=WIDTH):
    # All three ratios/relative polynomial products have length width.
    m,n,o = map(min,(h,e,a))
    assert (m-n,m-o)==(1620,1944)
    assert m+5*o==6*n
    hd,ed,ad = (shift(X,-k,width) for X,k in [(h,m),(e,n),(a,o)])
    N = add(mul(hd,power(ad,5,width),width),power(ed,6,width))
    _,R=ratio(h,e,width)
    _,S=ratio(h,a,width)
    Q=add(power(R,6,width),power(S,5,width))
    # Q=H'^5 N/(E'^6 A'^5), with common powers of t stripped.
    assert mul(Q,mul(power(ed,6,width),power(ad,5,width),width),width)==mul(power(hd,5,width),N,width)
    return Q,N,R,S,6*n

def compose(a, U, width):
    """a(t U(t)) retaining width terms from its least exponent."""
    n=min(a)
    out={}
    for k,v in a.items():
        if k-n>=width:continue
        out=add(out,{i+k-n:v*c%P for i,c in power(U,k,width-(k-n)).items()})
    return shift(out,n,n+width)

def pullback(a,U,width):
    n=min(a)
    dphi={i:(i+1)*v%P for i,v in U.items() if (i+1)*v%P}
    return shift(mul(shift(compose(a,U,width),-n,width),dphi,width),n,n+width)

if __name__ == '__main__':
    words=['0'*20+'12221012112','0'*19+'12221012212',
           '11111012112','11111012211','11111012212']
    for i,w in enumerate(words):
        h,e,a=raw_word(w)
        Q,N,R,S,n=measure(h,e,a)
        # Confirm the published quotient terms through relative degree 72.
        u=(1,0,1,0,0)[i]
        r54=1 if i<2 else 2
        assert {k:v for k,v in R.items() if k<=72}=={0:1,54:r54,**({72:1} if u else {})}
        assert {k:v for k,v in S.items() if k<=72}=={0:2,**({72:1} if u else {})}
        if u:
            assert first(Q,WIDTH)==(72,2) and first(N,WIDTH)==(72,1)
        else:
            assert all(k>=73 for k in Q) and all(k>=73 for k in N)
        assert (min(Q)+9720,Q[min(Q)]) == [(9792,2),(9828,1),(9792,2),(9831,1),(9828,1)][i]
        def fmt(X,base):
            return str((base+min(X),X[min(X)])) if X else f'clipped >= {base+WIDTH}'
        print(w, 'Q',fmt(Q,9720),'N',fmt(N,n))
        # Exhaust all 54 substitutions t*(a+b*t+c*t^2+d*t^3), a != 0.
        # Compare transformed Q itself and the covariant N (not just its order).
        tested=0
        for coeffs in product((1,2),range(3),range(3),range(3)):
            U={i:v for i,v in enumerate(coeffs) if v}
            # Width 73 is sufficient for the displayed distinguishing coefficient.
            wid=73
            q2,n2,_,_,nbase=measure(*(pullback(x,U,wid) for x in (h,e,a)),width=wid)
            q0=shift(Q,9720,9720+WIDTH)
            n0=shift(N,n,n+WIDTH)
            expected_q=shift(compose(q0,U,WIDTH),-9720,wid) if q0 else {}
            dphi={i:(i+1)*v%P for i,v in U.items() if (i+1)*v%P}
            expected_n=mul(shift(compose(n0,U,WIDTH),-n,wid),power(dphi,6,wid),wid) if n0 else {}
            assert nbase==n and q2==expected_q and n2==expected_n
            assert q2==({72:2} if u else {})
            tested+=1
        assert tested==54
        print('  common substitutions verified:',tested)
    print('PASS: five integer-ghost witnesses; 270 common substitutions')
