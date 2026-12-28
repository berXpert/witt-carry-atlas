"""Check the C14.75 coefficient controls, then budget the first C14.74 triple."""
from math import comb, isqrt
from pathlib import Path
from subprocess import check_output
from sys import argv
from ast import literal_eval

from flint import arb, ctx

if not __debug__:
    raise RuntimeError("Assertions required")
ctx.prec = 192
signed = Path(__file__).resolve().parents[2] / "signed"


def layer(n):
    m = 3**n
    b = (m - 2 + (-1)**n)//4
    return b, m - 1 - b


# Read the paired differences, independently testing the target trit even
# when the first nonzero term occurs later.
rows = (signed / "excessone/replay.txt").read_text().splitlines()
assert len(rows) == 8
for i, (M, n, H, expected) in enumerate([
    (602329208, 2, 1, 1), (602329208, 3, 1, 1),
    (232530200, 3, 3, 2), (232530200, 4, 3, 0)
]):
    assert list(map(int, rows[2*i].split()[-8:-5])) == [M, n, H]
    row = list(map(int, rows[2*i+1].split()[4:]))
    assert len(row) == 3**n
    b, prec = layer(n)
    target = H + 3
    assert target < prec
    coeff = [sum(comb(j, k)*v for j, v in enumerate(row)) % 3
             for k in range(b + target + 1)]
    assert not any(coeff[:-1]) and coeff[-1] == expected
    print("control M n target trit", M, n, target, expected)

# Bind the model to the first archived row and check the period-grid probes.
tests = [s for s in (signed / "fixedrank/family.gp").read_text().splitlines()
         if s.startswith("test(") and s[5].isdigit()]
assert len(tests) == 11 and tests[0] == "test(13,88499,1);"
gp = """
default(recover,0);
m=13^3*88499;q=(m+16)/729;r=(m+25)/72;
E=ellinit([0,-45*q,0,32*q*r,0]);G=ellglobalred(E);
print([q,r,E.a2,E.a4,G[1],G[2][1],ellrootno(E),ellap(E,3),ellap(E,13),elllocalred(E,13)[2]]);
print([p|p<-factor(G[1])[,1],elllocalred(E,p)[4]%3==0]);
print([ellap(E,p)|p<-[3,5,17]]);
quit
"""
lines = check_output([argv[1], "-fq"], input=gp, text=True).splitlines()
model, marks, traces = map(literal_eval, lines)
q, r, A, B, M, *local = model
assert [q,r] == [266711,2700449] and M == 2*13*88499*q*q*r
assert local == [2,1,0,1,7] and marks == [13]
assert traces == [0,-4,-6]
for ell in (3,5,7,11,13,17,19,37,43,67,163):
    assert any(p != ell and M % p and pow(t*t-4*p, (ell-1)//2, ell) == ell-1
               for p,t in zip((3,5,17), traces))
assert A < 0 and all(x > 0 and isqrt(x)**2 != x for x in (B, A*A-4*B))
disc = arb(A*A-4*B).sqrt()
v = (-A+disc)/2
omega = arb.pi() / v.sqrt().agm(disc.sqrt())
assert arb("0.00108805") < omega < arb("0.00108806")
print("q r A B conductor", q, r, A, B, M)
eta = 2*arb.pi()/arb(M).sqrt()
assert layer(1)[1] == 2 and (13**2-1) % 9 != 0
for n in (2, 3):
    b, prec = layer(n)
    assert 4 < prec
    Q = 3**(n+1)
    print("layer raw-index precision", n, b+4, prec)
    for scale, bits in ((4,80), (8,128)):
        J = isqrt(scale**2*M)+1
        tail = 16*(-eta*J).exp()/((1-(-eta/Q).exp())*omega)
        rounding = 8*Q*J*(2*J+2)/(2**bits*omega)
        if scale == 4:
            assert tail > 1 and rounding > 1
        else:
            assert tail < arb("0.0001") and rounding < arb("0.0001")
            assert ((-eta).exp()*2**bits).floor().unique_fmpz() is not None
            print("J QJ", J, Q*J)
