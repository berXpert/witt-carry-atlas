"""K1 finite replay. Run from this directory with assertions."""
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
from subprocess import check_output
import sys

sys.path[:0] = ['../blocks', '../contact25']
sys.path.insert(0, '../contact31')
from wide import correction, linear, combine
import predict
from tails import back

if not __debug__:
    raise RuntimeError("enable assertions")


@lru_cache(None)
def ghost(w, cap):
    data = check_output([sys.argv[1]], input=f'{w} {cap} 2\n', text=True)
    a, b = [list(map(int, row)) for row in data.split()]
    assert len(a) == len(b) == cap+1
    return a, b


def poly(a, start, stop):
    return {i:a[i] for i in range(start, stop) if a[i]}


def plus(*terms):
    out = {}
    for k, f in terms:
        for i, v in f.items():
            predict.add(out, i, k*v)
    return out


def mul(f, g, cap):
    out = {}
    items = sorted(g.items())
    for i,u in f.items():
        for j,v in items:
            if i+j >= cap:
                break
            predict.add(out,i+j,u*v)
    return out


def cube(f, cap):
    return {3*i:v for i,v in f.items() if 3*i < cap}


def graph(w):
    m = 3**(len(w.lstrip('0'))//2)
    cap = 16*m
    a,b = ghost(w, 6*m-1)
    x,s = a[2*m],b[4*m]
    assert x*s and not any(a[:2*m]) and not any(b[:4*m])
    A,B = poly(a, 2*m, 4*m),poly(b, 4*m, 6*m)
    # B starts at the excluded g cutoff. E is needed below 6m.
    g = plus((s,A))
    E = plus((s,B),(-1,mul(A,A,6*m)))
    g2 = mul(g,g,6*m)
    g5 = mul(g2,cube(g,cap),12*m)
    h = plus((1,mul(g5,plus((1,g2),(1,E)),cap)),(1,cube(E,cap)))
    C = {i-15*m:x*s*v%3 for i,v in h.items()}
    row = {-m:1}
    for f,k,u,l in [(A,3*m,-x,s),(B,5*m,s,x)]:
        for i,v in f.items():
            if i == k-m:
                continue
            if i-k < m//3:
                predict.add(row,i-k,u*v)
            if 3*(i-k) < m//3:
                predict.add(row,3*(i-k),l*v)
    assert row == {i:v for i,v in C.items() if i < m//3}
    return x,s,E,h,C


def small():
    words = ['11121112111121222','11121112112121222','11221112112121222']
    m = 6561
    data = [graph(w) for w in words]
    for k in (2,3):
        diff = plus((1,data[0][k]),(-1,data[1][k]))
        print('first projected difference', ['E','H'][k-2],
              min((i for i in diff if i%3),default=None))
    for x,s,E,h,C in data:
        assert min(i for i in h if i%3)==98900
        assert not any(i%3 for i in E if i<5*m+460)
    for w,(x,s,E,h,C),r in zip(words,data,[243,459,459]):
        assert min(C)==r and C[r]==1
        print(w,x,s,'E visible',min((i for i in E if i%3),default=None),
              'offset',r,'ratio',Fraction(9*m+r,378*m))

    v,w = '011111','0011111'
    a,b = graph(v),graph(w)
    assert a[:2]==b[:2] and a[3]==b[3]
    u,t = graph(v+'11')[4],graph(w+'11')[4]
    r = min(plus((1,u),(-1,t)))
    assert (r,u.get(r,0),t.get(r,0))==(10,0,2)
    print('descent',a[:2],sorted(a[4].items()),r,u.get(r,0),t.get(r,0))


def probe(z,w):
    # Negative coefficients, including the standalone term at -M.
    A,B = predict.slots(w)
    x,s = A[0],B[0]
    assert s
    m = 3**(len(w)//2)
    n = m//729
    neg = {-m:1}
    for i,(a,b) in enumerate(zip(A[1:],B[1:]),1):
        r = -(m//3**i)
        predict.add(neg,r,-x*a+s*b)
        predict.add(neg,3*r,s*a+x*b)
    assert (not neg)==predict.quiet(A,B)

    # Verify the two-loss path independently of silence.
    state = (s,0,(-x%3,s,0,0),(s,x,0,0))
    for a,b in reversed(list(zip(w[9::2],w[10::2]))):
        state = back(state,int(a),int(b),x)
        assert state is not None
    assert state[:2]==(predict.slots(w[:9])[1][0],2) and not state[2][0]

    a,b = ghost('0'*z+w[:9],458)
    D,U,V,d = correction(w)
    L = combine(linear(a[243:],b[405:],U,V,d),D)
    assert n == 3**d
    r = next(i for i,v in enumerate(L) if v)
    assert r < 54
    return (r,L[r],Fraction(min(neg,default=r*n),n))


def controls():
    for w in ['122211211112112121222','211112122221221212111']:
        assert probe(0,w)==(51,1,51)
        print('block seed',w,51,1)
    counts = {}
    for line in Path('../contact26/expected.txt').read_text().splitlines():
        if line.startswith('set '):
            _,z,k,w = line.split()
            assert probe(int(z),w)==(51,1,51)
            counts[z,k] = counts.get((z,k),0)+1
    print('winners',sorted(counts.items()))
    for labels,suffix,r,signs in [
        ((0,1),'112211'+'2211'*2+'112111121222',27,(1,1)),
        ((14,46),'112112211221212111',18,(1,2)),
        ((0,1),'1121211221212111',0,(1,2))]:
        for label,c in zip(labels,signs):
            w = format(label%32,'05b').translate(str.maketrans('01','12'))+suffix
            hit,trit,first = probe(label//32,w)
            assert (hit,trit)==(r,c)
            assert first == (-729 if label==0 or r==0 else r)
            print('label',label,'hit',hit,trit,'first',first,
                  'ratio',(6561+first)/275562)


def transport():
    # Carry a fixed absolute surplus over the centered cut through two pairs.
    for w in ('011111','0011111','11121'):
        m = 9
        surplus = 9
        a,b = ghost(w,5*m+surplus-1)
        A,B = poly(a,2*m,3*m+surplus),poly(b,4*m,5*m+surplus)
        for i,j in ((1,1),(2,1)):
            p,q = 9*m+surplus,15*m+surplus
            Y = plus((1,B),(-i,mul(A,A,5*m+surplus)))
            A3 = cube(A,p)
            A4 = mul(A3,A,p)
            X = plus((1,A3),(i,A4),(1,mul(A4,A,p)),(-j,mul(Y,Y,p)))
            Y3 = cube(Y,q)
            W = plus((1,Y3),(j,mul(Y3,Y,q)))
            w += str(i)+str(j)
            m *= 3
            a,b = ghost(w,q-1)
            assert X==poly(a,0,p) and W==poly(b,0,q)
            A,B = X,W
    print('transport 3 paths, surplus 9, scales 9 27 81')


if __name__ == '__main__':
    small()
    controls()
    transport()
