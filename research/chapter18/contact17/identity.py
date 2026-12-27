"""Laurent and sparse identities. Run with assertions from this directory."""
from itertools import product
from runpy import run_path

if not __debug__:
    raise RuntimeError('enable assertions')
lib = run_path('../contact16/proof.py')
P,T,C,D = (lib[key] for key in ['P','T','C','D'])
api = lib['api']
suffix = '112112121222'


def slot_check(x,block):
    # Affine row on the two tail polynomials: constant and unit impulses.
    for i,j in [(0,0),(1,0),(0,1)]:
        a,b = (x%3,i),(1,j)
        w = block+suffix
        for u,v in zip(w[::2],w[1::2]):
            a,b = api['step'](a,b,int(u),int(v))
        g,f = api['read'](a,b)
        result = [(r+g[0]*s+t)%3 for r,s,t in zip(g,f,f[1:]+[0])]
        actual = sum((T(k)*v for k,v in enumerate(result)),P())
        assert actual==(T(0)+T(1)*x)**2*x*(T(0)*(1-i-x*j)+T(1)*(-j))


def low(row):
    return sum((T(-i)*v for i,v in zip((9,3,1),row)),P())


def test_slots(x,L):
    base = P({k:v for k,v in L.items() if k[0]==0})
    assert base*(-x)==(D+D**27*x+C**3+C**9*(-x)+C**27).frob(81)
    shifted = P({k:v for k,v in L.items() if k[0]>0})*(-x)
    delta = lib['difference'](L,x)
    for poly,bound in [(shifted,51),(delta,459)]:
        for i,j,k in poly:
            for n in (j,k):
                if n:
                    assert 81*i-27*(j+k)+26*lib['power'](n)>81*bound
    for c,d,e in product(range(3),repeat=3):
        a = low([1-x*c,-x*d-c,-x*e-d])
        b = low([c,d,e])
        target = T(27*27)*(2-c*c)+T(45*27)*(c*(d-1))+T(51*27)*(1-d+c*e)
        assert shifted.sub(27,a,b).cut(27*51)==target
        assert not delta.sub(27,a,b).cut(27*459)


def test_21(x,L):
    U = lib['pull'](L,51,x,0,2,1)
    # At beta zero and with all B slots zero, D has nonnegative order.
    kept = P({k:v for k,v in U.items() if k[0]>=0 and 3*k[0]-k[1]<=459})
    assert kept==T(153)*(-x)+D**243*x+D**729+D**2187*(-x)+D**6561*(-1)


for x in (-1,1):
    slot_check(x,'')
    slot_check(x,'2211')
    L = lib['suffix'](x)
    test_slots(x,L)
    test_21(x,L)
    print('verified sign',x,'on 27 triples')
