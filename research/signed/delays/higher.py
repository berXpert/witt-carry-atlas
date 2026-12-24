"""Recover centered jets through W^5 from normalized log moments on level 96."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "unit-tests"))
from logs import kernel, logarithm, moments, pieces, series

N = 34
M = 3**12
width = ((N+1)*M**2).bit_length()
mask = 2**width-1


def product(a, b):
    # Ordinary convolution, with a reduction after every multiplication.
    z = a*b
    out = 0
    for j in range(N+1):
        out |= ((z & mask) % M) << (width*j)
        z >>= width
    return out


def integrals(d, data, order):
    states, index, x, y = data
    D, terms = kernel(d)
    den = pow(D,-1,3*M)
    eps = dict(terms)[3]
    out = [[0,0] for _ in range(order)]
    for u, chi in terms:
        for j in range(3):
            if (u*den+j) % 3 == 0:
                continue
            for sign, key, (a,b,c,e) in pieces((u,1,D,0),j,states):
                inv = pow(a,-1,3*M)
                v = (u*den+b*inv) % (3*M)
                r = (e*D+u*c)*pow(b*D+u*a,-1,3*M) % (3*M)
                t = c*inv % (3*M)
                # log(w)/3, with all digits in [0,M).
                z = logarithm(v)//3
                for i,(l,h) in enumerate(zip(series(r),series(t)),1):
                    z |= ((l-h)//3 % M) << (width*i)
                off = index[key]
                square = product(z,z)
                power = square
                for i in range(order):
                    if i:
                        power = product(power,square)
                    a0 = b0 = 0
                    digits = power
                    for k in range(off,off+N+1):
                        w = digits & mask
                        a0 += w*y[k]
                        b0 += w*x[k]
                        digits >>= width
                    out[i][0] -= sign*chi*a0
                    out[i][1] -= sign*chi*eps*b0
    ell = logarithm(4)//3
    for j,row in enumerate(out,1):
        assert row[1] % 3 == 0
        scale = pow((4 if D==d else 8)*ell**(2*j),-1,M)
        row[:] = [Q(a*scale % (M//3),factorial(2*j)) for a in (row[0],row[1]//3)]
    return out


def mul(a,b):
    return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(len(a))]


def jets(d, data, order):
    raw = integrals(d,data,order)
    cond = (32 if d%2 else 16)*d*d
    h = 0
    for k in range(1,13):
        h, = [x for x in (h+j*3**(k-1) for j in range(3))
              if cond*pow(4,x,3**(k+1)) % 3**(k+1) in (1,3**(k+1)-1)]
    W = [0]+[Q(2,factorial(2*j)) for j in range(1,order+1)]
    result = []
    for side in (0,1):
        # The even multiplier is cosh(hX/2) times the centered Pollack product.
        A = [Q(h,2)**(2*j)/factorial(2*j) for j in range(order+1)]
        for i in range(2-side,9,2):
            A = mul(A,[1]+[Q(2*3**((i-1)*2*j),3*factorial(2*j))
                            for j in range(1,order+1)])
        row = [0]+[v[side] for v in raw]
        values = []
        for j in range(1,order+1):
            A = mul(A,W)
            assert A[j] == 1
            c = row[j]
            values.append(c.numerator*pow(c.denominator,-1,729) % 729)
            row = [r-c*s for r,s in zip(row,A)]
        result.append(values)
    u,v = result
    q = [(a*v[0]-b*u[0]) % 729 for a,b in zip(u[1:],v[1:])]
    return [d,u,v,q]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    data = moments(N)
    for d in [265,1003,323,674,866,1195,1217,1633,1649,1745,1858]:
        print(jets(d,data,5 if d in (265,1003) else 2),flush=True)
