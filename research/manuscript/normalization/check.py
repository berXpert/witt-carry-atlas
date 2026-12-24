"""Recover E34 paired symbols directly from Fourier expansions at conductor 18496."""
import json
from math import prod
from pathlib import Path
import subprocess
import sys

from flint import arb, ctx, fmpz_poly

ROOT = Path(__file__).resolve().parents[2]
N, H, LAST = 18496, 136, 6
Y = fmpz_poly([0, 1])


def coefficients(gp):
    length = 8 * H * 3**(LAST+1)
    code = f"""
E=ellinit([-1156,0]);
R=ellglobalred(E);
print([R[1],R[2][1],ellrootno(E),ellap(E,3)]);
print(ellan(E,{length}));
B=ellinit([-1,0]);
print([ellglobalred(B)[1],ellrootno(B)]);
print(ellan(B,128));
"""
    result = subprocess.run([gp, "-fq", "-s", "256M"], input=code, text=True,
                            capture_output=True, check=True)
    if result.stderr:
        raise RuntimeError(result.stderr)
    reduction, coeff, control, first = map(json.loads, result.stdout.splitlines())
    assert reduction == [N, 1, 1, 0] and len(coeff) == length and H*H == N
    assert control == [32, 1] and len(first) == 128
    return [(m, a) for m, a in enumerate(coeff, 1) if a], first


def check_control(first, omega1):
    """Split the central path on E1 at the fixed point of Fricke."""
    rho = (-2 * arb.pi()/arb(32).sqrt()).exp()
    central = 2 * sum(a*rho**m/m for m, a in enumerate(first, 1))
    central += arb(0, 4*rho**129/(1-rho))
    assert abs(central/omega1 - arb(1)/4) < arb("1e-35")
    assert abs(central/(2*omega1) - arb(1)/8) < arb("1e-35")
    print("E1 central ratios within 1e-35 of 1/4 (least) and 1/8 (full)")


def paired(den, coeff, period):
    """Split the path to a/den at height 1/(den*sqrt(N)) and apply Fricke."""
    cutoff = 8 * H * den
    rho = (-2 * arb.pi() / (H * den)).exp()
    tail = 2 * rho**(cutoff+1) / (1-rho)
    assert 4 * tail / period < arb("1e-14")
    # Group the truncated cosine sums by m modulo den.
    sums = [arb(0)] * den
    power, previous = arb(1), 0
    gaps = {}
    for m, a in coeff:
        if m > cutoff:
            break
        gap = m - previous
        if gap not in gaps:
            gaps[gap] = rho**gap
        power *= gaps[gap]
        sums[m % den] += a*power/m
        previous = m
    cosines = [(arb(2*j)/den).cos_pi() for j in range(den)]
    terms = [(m, x) for m, x in enumerate(sums) if not x.is_zero()]

    def half(a):
        return sum(x*cosines[(a*m) % den] for m, x in terms) + arb(0, tail)

    row = []
    for j in range(den//3):
        a = pow(4, j, den)
        k = (-pow(N*a, -1, den)) % den
        symbol = 2*(half(a) + half(k))/period
        # Shared grid input: the level-32 Manin argument gives 4(2s) integral.
        four = (4*symbol).unique_fmpz()
        assert symbol.rad() < arb("1e-14") and four is not None and four % 4 == 0
        row.append(int(four)//4)
    return row


def verify(n, rows):
    row = rows[n]
    size = 3**n
    assert len(row) == size and sum(row) == 0
    if n >= 2:
        for i in range(size//3):
            assert sum(row[i::size//3]) == -rows[n-2][i % (size//9)]
    # Work first in Z[Y] with both choices of generator.
    factors = [1 + Y**(3**i) + Y**(2*3**i) for i in range(n)]
    opposite = prod(factors[n % 2::2], start=fmpz_poly([1]))
    same = prod(factors[(n+1) % 2::2], start=fmpz_poly([1]))
    assert (Y-1)*same*opposite == Y**size - 1
    modulus = 3**((n+1)//2)
    lower = fmpz_poly(rows[n-1]*3)
    assert lower % factors[-1] == 0
    if n == 3:
        assert row[1] == 8 and row[-1] == 2
    values = []
    for orientation in (1, -1):
        theta = fmpz_poly([row[(orientation*i) % size] for i in range(size)])
        # Pollack's factor 3^(floor(n/2)+1) divided by alpha^(n+1+[even n]).
        exponent = n+1+int(n % 2 == 0)
        sign = 3**(n//2+1) // (-3)**(exponent//2)
        p, rem = divmod(sign*theta, opposite)
        assert not rem and p(1) == 0 and p.derivative()(1) % modulus == 0
        assert opposite % factors[-1] and theta % factors[-1]
        # The raw quotient retains augmentation. The linear coefficient of
        # same(1+T) vanishes modulo its constant, so no carry is needed here.
        assert same(1) == modulus and same.derivative()(1) % modulus == 0
        quadratic = int(p.derivative().derivative()(1))//2
        values.append(quadratic % modulus)
        if n == 3 and orientation == 1:
            canonical = (p % same)(1+Y)
            assert [int(canonical[i]) for i in range(3)] == [-18, -126, -634]
    assert values[0] == values[1]
    return (n, size*3, size, opposite.degree(), sign, modulus, values[0])


def main(gp):
    if not __debug__:
        raise SystemExit("Enable assertions")
    ctx.prec = 160
    coeff, first = coefficients(gp)
    period = (arb(1)/4).gamma() * arb(1/2).gamma() / (2*(arb(3)/4).gamma()*arb(34).sqrt())
    assert arb("0.44967916072332559") < period < arb("0.44967916072332560")
    check_control(first, period*arb(34).sqrt())
    rows = [paired(3**(n+1), coeff, period) for n in range(LAST+1)]
    assert rows[0] == [0] and rows[1] == [16, -8, -8]
    print("n conductor count deg(B) sign modulus quadratic")
    for n in range(1, LAST+1):
        print(*verify(n, rows))
    # The archive is first opened after all interval and polynomial calculations.
    archive = json.loads((ROOT / "cyclotomic/vela/theta.json").read_text())
    assert all(rows[n] == archive[str(n)] for n in range(1, LAST+1))
    print(sum(map(len, rows[1:])), "paired symbols agree with the exact archive")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "gp")
