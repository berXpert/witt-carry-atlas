"""Real Manin symbols by CRT and linear algebra, independent of PARI."""
from itertools import product
from math import gcd, comb, prod


def accumulate(row, index, value, p):
    v = (row.get(index, 0) + value) % p
    if v:
        row[index] = v
    else:
        row.pop(index, None)


class Manin:
    """A presentation on edges {g0,g infinity}, modulo a small prime."""
    def __init__(self, primes, p):
        self.primes = primes
        self.level = N = prod(primes)
        self.p = p
        factors = [N//q*pow(N//q, -1, q) for q in primes]
        self.lifts = []
        self.ids = {}
        for k in product(*(range(q+1) for q in primes)):
            c = sum(t for a, t, q in zip(k, factors, primes) if a != q) % N
            d = sum(t*(a if a != q else 1) for a, t, q in zip(k, factors, primes)) % N
            c = c or N
            while gcd(c,d) != 1:
                d += N
            self.ids[k] = len(self.lifts)
            self.lifts.append((c,d))
        self.space = {}
        for i,(c,d) in enumerate(self.lifts):
            assert i == self.index(c,d)
            self.insert(((i,1),(self.index(d,-c),1)))
            self.insert(((i,1),(self.index(d,-c-d),1),(self.index(-c-d,c),1)))
            self.insert(((i,1),(self.index(-c,d),-1)))
        self.free = [i for i in range(len(self.lifts)) if i not in self.space]
        self.coords = {j: {i: 1} for i,j in enumerate(self.free)}
        for j in sorted(self.space,reverse=True):
            row = {}
            for k,b in self.space[j].items():
                if k != j:
                    for l,t in self.coords[k].items():
                        accumulate(row,l,-t*b,p)
            self.coords[j] = row
        if p == 3:
            self.masks = [pack(self.coords[j]) for j in range(len(self.lifts))]

    def index(self,c,d):
        return self.ids[tuple((d*pow(c,-1,q))%q if c%q else q for q in self.primes)]

    def insert(self, terms):
        p = self.p
        row = {}
        for j,b in terms:
            accumulate(row,j,b,p)
        while row:
            i = min(row)
            if i not in self.space:
                u = pow(row[i],-1,p)
                self.space[i] = {j:b*u%p for j,b in row.items()}
                return
            t = row[i]
            for j,b in self.space[i].items():
                accumulate(row,j,-t*b,p)

    def path(self,a,b):
        # Lift the path infinity --> a/b as consecutive unimodular edges.
        prev,cur = 1,0
        while b:
            q,r = divmod(a,b)
            cur,prev = (q*cur+prev)%self.level,cur
            yield self.index(cur,prev)
            a,b = b,r

    def hecke(self,j,l):
        c,d = self.lifts[j]
        a = pow(d,-1,c)
        b = (a*d-1)//c
        assert a*d-b*c == 1
        for u,v,sign in ((a,c,1),(b,d,-1)):
            for i in range(l):
                for k in self.path(u+i*v,l*v):
                    yield k,sign
            if self.level%l:
                for k in self.path(l*u,v):
                    yield k,sign

    def matrix(self,l):
        matrix = []
        for j in self.free:
            row = {}
            for k,b in self.hecke(j,l):
                for i,t in self.coords[k].items():
                    accumulate(row,i,b*t,self.p)
            matrix.append(row)
        return matrix


# Two masks encode coefficients 1 and -1. No modulus other than 3 here.
def pack(row):
    return tuple(sum(1<<j for j,u in row.items() if u==t) for t in (1,2))


def add(a,b,c,d):
    return ((a^c)&~(b|d)) | (b&d), ((b^d)&~(a|c)) | (a&c)


popcount = getattr(int, "bit_count", lambda z: bin(z).count("1"))


def evaluate(a,b,u,v):
    return (popcount((a&u)|(b&v))-popcount((a&v)|(b&u)))%3


def impose(m,basis,p,ap):
    for j in m.free:
        a,b = 0,0
        for k,t in m.hecke(j,p):
            c,d = m.masks[k]
            a,b = add(a,b,c,d) if t==1 else add(a,b,d,c)
        c,d = m.masks[j]
        for _ in range(-ap%3):
            a,b = add(a,b,c,d)
        while a|b:
            i = (a|b).bit_length()-1
            if b >> i:
                a,b = b,a
            if i not in basis:
                basis[i] = (a,b)
                break
            u,v = basis[i]
            a,b = add(a,b,v,u)
    return len(m.free)-len(basis)


def frob(p):
    return p - sum((y*y+x*y-x**3+x*x+41*x-81)%p == 0 for x in range(p) for y in range(p))


def solve(m):
    basis = {}
    trace = [len(m.lifts),len(m.free)]
    tests = [(2,-1),(3,0),(13,1 if 13 in m.primes else 14)]
    if m.level == 6838:
        tests.extend((p,frob(p)) for p in (5,7))
    for p,ap in tests:
        trace.append(impose(m,basis,p,ap))
    print(m.level, trace)
    i, = set(range(len(m.free)))-set(basis)
    u,v = 1<<i,0
    for j in sorted(basis):
        x = -evaluate(*basis[j],u,v) % 3
        if x == 1:
            u |= 1<<j
        if x == 2:
            v |= 1<<j
    vals = [evaluate(*ab,u,v) for ab in m.masks]
    for j,(c,d) in enumerate(m.lifts):
        assert (vals[j]+vals[m.index(d,-c)])%3 == 0
        assert (vals[j]+vals[m.index(d,-c-d)]+vals[m.index(-c-d,c)])%3 == 0
        assert vals[j] == vals[m.index(-c,d)]
    for p,ap in tests:
        for j in m.free:
            assert (sum(vals[k]*t for k,t in m.hecke(j,p))-ap*vals[j])%3 == 0

    def symbol(a,b):
        return sum(vals[k] for k in m.path(a,b))%3
    return symbol, vals


def exclude():
    left = set(range(-3,4))
    for p in (5,7,11,17,19,23,29,31,37,41):
        m = Manin((2,263),p)
        B = m.matrix(3)
        for t in sorted(left):
            m.space = {}
            for j,row in enumerate(B):
                m.insert([*row.items(),(j,-t)])
            if len(m.space)==len(m.free):
                left.remove(t)
        print("T3 candidates after mod",p,sorted(left))
        if not left:
            return
    assert not left


def order(row):
    for k in range(len(row)):
        if sum(comb(i,k)*v for i,v in enumerate(row))%3:
            return k
    return None


def mul(P,n,p):
    # (x,y) -> (x,y+x/2), so the new quadratic coefficient is -3/4.
    x,y = P
    y = (y+x*pow(2,-1,p))%p
    x %= p
    a = -3*pow(4,-1,p)%p
    Q = None
    for _ in range(n):
        if Q is None:
            Q = (x,y)
            continue
        u,v = Q
        if x == u:
            if (y+v)%p == 0:
                Q = None
                continue
            slope = (3*x*x + 2*a*x - 41)*pow(2*y,-1,p)%p
        else:
            slope = (v-y)*pow(u-x,-1,p)%p
        r = (slope*slope-a-x-u)%p
        Q = r,(slope*(x-r)-y)%p
    return Q


def check_curve():
    b2,b4,b6,b8 = -3,-82,324,-3*81-41**2
    disc = -b2**2*b8-8*b4**3-27*b6**2+9*b2*b4*b6
    assert disc == 2**2 * 13**3 * 263 and gcd(b2*b2-24*b4,disc)==1
    assert [frob(p) for p in (2,3,13,263)] == [-1,0,1,-1]
    pts = [(-4,15),(0,9)]
    for x,y in pts:
        assert y*y+x*y == x**3-x*x-41*x+81
    for p in (37,53):
        size = p+1-frob(p)
        assert size%3 == 0 and size%9
        keep = [mul(P,size//3,p) is not None for P in pts]
        assert keep == [p==53,p==37]
        print("Points mod",p,"order",size,"nonzero projections",keep)
    print("Eigenvalues at 2,3,13,5,7", [frob(p) for p in (2,3,13,5,7)])


def main():
    check_curve()
    exclude()
    lo_space = Manin((2,263),3)
    hi_space = Manin((2,13,263),3)
    lower,_ = solve(lo_space)
    upper,edges = solve(hi_space)
    scale = None
    for n in range(6):
        m = 3**n
        b = (m-2+(-1)**n)//4
        a = [pow(4,i,3*m) for i in range(m)]
        lo = [lower(x,3*m) for x in a]
        hi = [upper(x,3*m) for x in a]
        raised = [(y-lower(13*x,3*m))%3 for x,y in zip(a,lo)]
        if n==0:
            assert lo == hi == raised == [0]
        else:
            if scale is None:
                j = next(i for i in range(m) if raised[i])
                scale = (hi[j]*raised[j])%3
            assert scale and hi == [y*scale%3 for y in raised]
            assert (order(lo),order(hi)) == (b+1,b+2)
        print(n,b,order(lo),order(hi))
        if n in (1,2):
            print("rows",lo,hi)
    for i,(c,d) in enumerate(hi_space.lifts):
        a = pow(d,-1,c)
        b = (a*d-1)//c
        t = lower(a,c)-lower(b,d)-lower(13*a,c)+lower(13*b,d)
        assert (edges[i]-scale*t)%3 == 0
    print("Transfer scalar",scale,"checked on all",len(edges),"upper edges")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions.")
    main()
