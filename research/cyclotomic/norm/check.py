"""Rank-zero calibration and local determinant tests on E34. No GP or archives."""
from fractions import Fraction as F
from math import gcd, comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from vela.symbols import solve, path, divide
from unit.check import heights, unit_log


def twist(D):
    if D == 1:
        return [(0, 1, 1)]
    p = D//2
    assert p in (5,17,29) and D == 2*p
    d = 4*D
    return [(a,d,(1 if (a*a-1)%16 == 0 else -1)*(1 if pow(a,(p-1)//2,p)==1 else -1))
            for a in range(d) if gcd(a,d)==1]


def residue(a, modulus):
    return a.numerator*pow(a.denominator,-1,modulus) % modulus


def signed(table, D, k):
    # The rows give L_D^sign / (2 s_D) for D != 34, and L_34^sign otherwise.
    def M(a,b):
        return sum(table[i] for i in path(a,b))
    tw = twist(D)
    def twisted(x,y):
        return sum(M(a*y+d*x,d*y)*s for a,d,s in tw)
    g = twisted(0,1)
    s0 = F(g,4 if D==1 else 8)
    assert s0 == {1:F(1,4),10:2,58:2,34:0}[D]
    denom = g if D != 34 else 4
    prev = {}
    for n in range(1,2*k+1):
        b = 3**(n+1)
        r = [F(twisted(pow(4,j,b),b),denom) for j in range(3**n)]
        assert sum(r) == (0 if D==34 else -(-3)**(n//2))
        if n >= 3:
            older = prev[n%2][0]
            assert [sum(r[i::b//9]) for i in range(b//9)] == [-x for x in older]*3
        p = [(-1)**(n//2+1)*x for x in r]
        for i in range(n-1,0,-2):
            p = divide(p,i)
        m = 3**((n+1)//2)
        row = tuple(residue(sum(comb(j,i)*x for j,x in enumerate(p)),m)
                    for i in range(3))
        if n >= 3:
            assert all((a-b)%(m//3)==0 for a,b in zip(row,prev[n%2][1]))
        prev[n%2] = r, row
    print("D",D,"s0",s0,"signed rows",prev[1][1],prev[0][1])
    return prev[1][1], prev[0][1]


def det(x,y,m):
    def mul(a,b,k):
        return sum(a[i]*b[k-i] for i in range(k+1))
    d = [(mul(x[0],y[1],i)-mul(x[1],y[0],i)) % m for i in range(3)]
    assert d[:2]==[0,0]
    return d[2]


def arithmetic(m):
    (a,x),(b,y),(c,z) = [heights(F(u)) for u in (-2,-16,F(2178,49))]
    q = (b*x + a*y - (c-a-b)*(z-x-y)*pow(2,-1,m)) % m
    lam = unit_log(4,3*m)//3
    i = (9**3-1)//4
    j = 3*i+1
    f = residue(F(comb(2*i,i),comb(2*j,j)*289**(j-i)),m)
    return q,lam,f


def main():
    if not __debug__:
        raise RuntimeError("assertions required")
    table = solve()
    k = 4
    m = 3**k
    print("modulus",m)
    one,ten,aux = [signed(table,D,k) for D in (1,10,58)]
    failed = det(one,ten,m)
    delta = det(one,aux,m)
    assert failed%3==0 and failed%9 and delta%3
    print("Delta_10",failed,"Delta_58",delta)
    q,lam,f = arithmetic(m)
    target = (8*q*pow(lam,-1,m))**2 % m
    calib = (lam*f*delta*pow(4,-1,m))**2 % m
    print("q lambda f",q,lam,f)
    print("target square",target,"calibration square",calib)
    curve = signed(table,34,k)
    ratio = 2*det(one,curve,m)*pow(delta,-1,m) % m
    print("cross derivative ratio",ratio)
    assert calib*ratio**2 % m == target
    assert curve[0][1]==curve[1][1]==0
    print("square comparison passed via interpolation")


if __name__ == "__main__":
    main()
