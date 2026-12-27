"""Finite polynomial identities for repeated block insertion over F_3."""
from fractions import Fraction
from runpy import run_path
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError("enable assertions")


class P(dict):
    """Monomials T^i C^j D^k, including Laurent powers of T."""
    def __add__(self, other):
        out = P(self)
        for key, v in other.items():
            out[key] = (out.get(key, 0) + v) % 3
            if not out[key]:
                del out[key]
        return out

    def __mul__(self, other):
        if isinstance(other, int):
            return P({key:v*other%3 for key,v in self.items() if v*other%3})
        out = P()
        for (i,j,k),v in self.items():
            for (a,b,c),w in other.items():
                key = i+a,j+b,k+c
                out[key] = (out.get(key,0)+v*w)%3
                if not out[key]:
                    del out[key]
        return out

    def frob(self, n):
        return P({(n*i,n*j,n*k):v for (i,j,k),v in self.items()})

    def __pow__(self, n):
        if n == 0:
            return T(0)
        if n%3 == 0:
            return (self**(n//3)).frob(3)
        return self*(self**(n-1))

    def sub(self, m, c, d):
        out = P()
        for (i,j,k),v in self.items():
            out += T(m*i)*v*(c**j)*(d**k)
        return out

    def cut(self, limit):
        return P({(i,j,k):v for (i,j,k),v in self.items() if 3*i-j-k <= 3*limit})


def T(i):
    return P({(i,0,0):1})


C = P({(0,1,0):1})
D = P({(0,0,1):1})


def power(n):
    return 1 if n%3 else 3*power(n//3)


def pull(poly, bound, x, beta, a, b):
    # In the output variable, unknown centered errors start at degree 1.
    for (i,j,k) in poly:
        for n in (j,k):
            if n:
                assert 3*i-j-k+4*power(n) > 3*bound
    A = T(0)*x+T(1)*C
    Z = D+C*(a*x)+T(1)*C**2*(-a)
    Y = T(0)*(beta-a)+T(1)*Z
    c = C**3+T(-1)*(A**4*a+Y**2*(-b))+T(1)*A**5
    d = Z**3+T(1)*Y**4*b
    return poly.sub(3,c,d).cut(3*bound)


def suffix(x):
    R,S = C*x,D*(-1)
    L = (S+T(1)*(R**2*(-1)+R*S+S**2))*x+R**3*(-1)+(R+S)**27
    # Bound is relative to the current scale.
    limit = Fraction(51,81)
    for beta,a,b in [(0,1,2),(1,1,2),(0,2,1),(1,1,1)]:
        L = pull(L,limit,x,beta,a,b)
        limit *= 3
        print('pull',limit,len(L))
    return L


def difference(L,x):
    once = pull(L,51,x,-1,1,1)
    twice = pull(once,153,x,1,2,2)
    return twice+L.frob(9)*(-1)


api = run_path('../support/check.py')


def slots(w):
    a,b = (3-int(w[0]),),(int(w[0]),)
    for i,j in zip(w[1::2],w[2::2]):
        a,b = api['step'](a,b,int(i),int(j))
    return a,b


def state(a):
    return (a+(0,0,0))[:4]


def check_cycle(delta,w):
    for i,j,k in delta:
        for n in (j,k):
            if n:
                assert 81*i-27*(j+k)+26*power(n) > 81*459
    a,b = slots(w)
    seen = set()
    while (state(a),state(b)) not in seen:
        seen.add((state(a),state(b)))
        def series(row):
            return sum((T(-i)*v for i,v in zip((9,3,1),row[1:])),P())
        err = delta.sub(27,series(a),series(b))
        assert not any(i<=459*27 for i,j,k in err), (w,err)
        a,b = api['step'](*api['step'](a,b,2,2),1,1)
    return len(seen)


def ghost(w):
    p = 3**(len(w)//2)
    rows = check_output([sys.argv[1]],input=f'{w} {6*p} 2\n',text=True).split()
    def tail(s,lo):
        return P({(i-lo,0,0):int(c) for i,c in enumerate(s) if i>lo-p and c!='0'})
    return p,tail(rows[0],3*p),tail(rows[1],5*p)


def readings(w, L):
    p,c,d = ghost(w)
    for i,j,k in L:
        for n in (j,k):
            if n:
                assert 3*i-j-k+4*power(n)>3*51
    groups = {}
    for shift in sorted({i for i,j,k in L if i>=0}):
        group = P({key:v for key,v in L.items() if key[0]==shift})
        val = group.sub(p,c,d)
        groups[shift] = P({key:v for key,v in val.items() if 0<=key[0]<=51*p})
    return groups


def silent(w):
    a,b = slots(w)
    assert b[0]==2 and api['first'](a,b) is None


if __name__=='__main__':
    suffix_word = '112112121222'
    with open('../contact15/comparison.txt') as rows:
        words = [line.split()[0] for line in rows if len(line.split()[0])>=17]
    # The last two word rows are the misplaced controls.
    matches,controls = words[:-2],words[-2:]
    seeds = [w[:-12] for w in matches if w.endswith('2')]
    assert len(seeds)==28 and all(w+suffix_word in matches for w in seeds)
    extra = {w for w in seeds if len(w)==11} - {w+'2211' for w in seeds if len(w)==7}
    assert extra=={'12211111211','12211121211'}
    assert all(w[0]+w[5:] in seeds and w[1:5]=='2211' for w in extra)
    assert controls==['1'+'2211'*2+'1'+i+'21'+suffix_word for i in '12']
    for x in (-1,1):
        L = suffix(x)
        delta = difference(L,x)
        print('sign',x,'difference',len(delta))
        assert len(delta)==15
        for w in seeds:
            if (int(w[0])+x)%3:
                continue
            assert slots(w)[1][0]==1
            for n in range(3):
                silent(w+'2211'*n+suffix_word)
            parts = readings(w,L)
            p = 3**(len(w)//2)
            assert sum(parts.values(),P())==T(51*p)*(-x)
            print(w,'states',check_cycle(delta,w))
            if w in extra or '12211'+w[1:] in extra:
                print('groups',[(s,i//p,v) for s,g in parts.items()
                                for (i,j,k),v in sorted(g.items()) if i%p==0])
                assert all(i%p==0 for g in parts.values() for i,j,k in g)
        if x == -1:
            for word in controls:
                silent(word)
                w = word[:-12]
                groups = readings(w,L)
                assert min(sum(groups.values(),P()).items())==((4374,0,0),2)
                assert all(i>4374 for s,g in groups.items() if s for i,j,k in g)
                p,c,d = ghost(w)
                print(w,'at 4374',[(j,k,v*(c**j*d**k).get((4374,0,0),0)%3)
                                    for (i,j,k),v in L.items() if i==0])
