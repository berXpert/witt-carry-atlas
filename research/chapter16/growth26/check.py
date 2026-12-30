"""Direct weighted ghost replay for 35 ternary digits, through residual degree 12."""
from collections import defaultdict
from math import comb
from itertools import product
from functools import lru_cache

N, J, H = 35, 17, 12
# Digit a occupies two bits at 2*(a-1). X_1^3=z^4 X_1.
# All other cube reductions cost at least 16 and vanish here.
MASK = sum(4**a for a in range(1, N))

def mul(p, q, limit):
    out = defaultdict(int)
    groups = [[] for _ in range(limit+1)]
    for (h, v), y in q.items():
        for k in range(h,limit+1):
            groups[k].append((h,v,y))
    for (d, u), x in p.items():
        if d > limit:
            continue
        for h, v, y in groups[limit-d]:
            w, e = u+v, d+h
            if (u&3)+(v&3) > 2:
                w -= 2
                e += 4
            if e > limit or (u & v & (2*MASK)) or (w & (w>>1) & MASK):
                continue
            out[e,w] += x*y
    return {k:v%27 for k,v in out.items() if v%27}

def power(p, a, limit):
    if not a:
        return {(0,0):1}
    if a==1:
        return {k:v for k,v in p.items() if k[0]<=limit}
    t = power(p,a//2,limit)
    u = mul(t,t,limit)
    return mul(u,p,limit) if a%2 else u

def add(out, p, shift, scale):
    for (e,w), v in p.items():
        out[e+shift,w] += scale*v

def divide(p):
    assert all(v%9 == 0 for v in p.values())
    return {k:v//9%3 for k,v in p.items() if v%27}

def coefficients(r):
    """Retain all digits from r onward. Split H=A+z^(2(m-r)) B."""
    A, B, multipliers = {}, {}, {}
    for m in range(1,N+2):
        a,b = defaultdict(int),defaultdict(int)
        for j in range(1,min(3**m,H+2)):
            a[j-1,0] = -9*comb(3**m,j)//3**m
        multipliers[m] = []
        for k in range(1,min(m,3)):
            l,q = m-k,3**k
            C = A[l].copy()
            if r < l:
                C[0,4**(l-1)] = 1
            add(a,power(C,q,H+1-q),q-1,-9//q)
            if l < r:
                continue
            for v in range(1,q+1):
                if l==r and v==q:
                    continue
                shift = q-1-2*k+2*(l-r)*(v-1)
                if shift>H:
                    break
                limit = H-shift
                multiplier = power(C,q-v,limit)
                if m > r+1+H//2:
                    assert v == 1 and l>r
                    multipliers[m].extend((shift+d,u,-x%3,l)
                        for (d,u),x in multiplier.items() if x%3)
                else:
                    U = {(0,4**(r-1)):1} if l==r else B[l]
                    V = mul(multiplier,power(U,v,limit),limit)
                    add(b,V,shift,(-9//q)*comb(q,v))
        A[m] = divide(a)
        if not multipliers[m]:
            B[m] = divide(b)

    # At later levels each term uses just one copy of B. Query the
    # corresponding reduced coefficients recursively. Multipliers are
    # free of X_1. No other variable can reduce through degree 12.
    @lru_cache(None)
    def coeff(m,e,w):
        if m in B:
            return B[m].get((e,w),0)
        total = 0
        for d,u,x,l in multipliers[m]:
            if d<=e and u<=w:
                v = w-u
                # Componentwise u <= w exactly when the subtraction
                # has no borrow in radix four. The low bit of
                # w XOR u XOR v records the incoming borrow at each
                # digit. B[l] can involve only digits strictly below l.
                if v < 4**(l-1) and ((w ^ u ^ v) & MASK) == 0:
                    total += x*coeff(l,e-d,v)
        return total%3
    return coeff


def main():
    rows = {2:[],4:[],8:[],10:[],12:[]}
    if not __debug__:
        raise SystemExit("Enable assertions to replay the check")
    get = {r:coefficients(r) for r in (1,2)}
    for t in range(6,19):
        i = N+1-t
        assert i>J
        w = sum(2*4**(d-1) for d in range(1,i))
        for c,h in enumerate(rows):
            digits = (c%3, c//3)
            r = 2 if digits[0]==2 else 1
            assert h == 2*r + 3*c - sum(digits)
            v = w-digits[0]-4*digits[1]
            rows[h].append(get[r](N+1,h,v))
    for c, (h,values) in enumerate(rows.items()):
        diffs = values
        heads = []
        while diffs:
            heads.append(diffs[0])
            diffs = [(y-x)%3 for x,y in zip(diffs,diffs[1:])]
        print(h,values,heads)
        r = 2 if c%3 == 2 else 1
        leading = 2-(c%3 if r == 1 else c//3)
        assert heads[h]*leading%3 == (-1)**(N+1-r+h)%3
        assert not any(heads[h+1:])
    assert all(any(sum(c*x for c,x in zip(coeff,col))%3 for col in zip(*rows.values()))
               for coeff in product(range(3), repeat=5) if any(coeff))
    print('rank 5')
if __name__ == '__main__':
    main()
