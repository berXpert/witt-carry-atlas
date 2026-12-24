"""Exact signed zero certificates from independent level-32 Manin symbols."""
from ast import literal_eval
from pathlib import Path
import subprocess
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "atlas"))
from audit import kernel
from symbols import divide, moment, solve


def profile(d, table, exe, control):
    delta, weights = kernel(d)
    data = [*table, delta, len(weights)] + [z for pair in weights for z in pair]
    output = subprocess.check_output([exe], text=True, input=" ".join(map(str, data)))
    rows = [list(map(int, line.split())) for line in output.splitlines()]
    assert len(rows) == (6 if d == 1745 else 8)
    projections = [next(control), next(control)]
    expected = {1745: [[[5,1],[5,1]], [[0],[53,42]]],
                1858: [[[4,7],[0]], [[19,5],[19,5]]]}
    assert projections == expected[d]
    print("d, projections at 11 and 59", d, projections)
    assert rows[:4] == [next(control) for _ in range(4)]

    scale = 2 if delta == d else 4
    for n, row in enumerate(rows, 1):
        assert len(row) == 3**n and sum(row) == 0
        for i in range(n-1, 0, -2):
            row = divide(row, i)
        factor = (-1)**(n//2 + 1)
        if n == 1:
            a = -54 if d == 1745 else -6
            assert row == [-scale*a, 2*scale*a, -scale*a]
            print("P1 / T^2", a)
        if n in (3,4):
            degree = next(j for j in range(10) if moment(row,j) % 3)
            assert degree == (8 if d == 1745 and n == 3 else 4)
            unit = factor*moment(row,degree)*pow(scale,-1,3) % 3
            print("layer, first unit, residue", n, degree, unit)
        if n >= len(rows)-1:
            mod = 3**((n+1)//2)
            mul = factor*pow(scale,-1,mod) % mod
            assert moment(row,1) % mod == 0
            a = moment(row,2)*mul % mod
            # The T^4 error may lose one trit from Phi_3 at odd levels.
            # The centering correction contains a factor of a, zero mod 9.
            c = moment(row,4)*mul % 9
            assert a % 9 == 0 and a % 27
            print("layer, modulus, quadratic, centered quartic mod 9", n, mod, a, c)
            if n % 2:
                ap, cp = a, c
            else:
                am, cm = a, c
    q = (cp*am-ap*cm) % mod
    print("quartic determinant mod", mod, q)
    minus = -am*pow(cm,-1,mod) % mod
    if d == 1745:
        assert (ap,cp,am,cm,q) == (9,3,9,4,18)
        assert minus == 18
        print("minus W mod 27", minus)
    else:
        assert (ap,cp,am,cm,q) == (9,8,18,1,54)
        plus = -ap*pow(cp,-1,mod) % mod
        assert (plus,minus) == (9,63)
        print("plus and minus W mod 81", plus, minus)


def main():
    exe, gp = sys.argv[1:]
    out = subprocess.run([gp, "-fq", "-s", "128M", here / "control.gp"],
                         check=True, text=True, capture_output=True)
    assert not out.stderr, out.stderr
    lines = iter(map(literal_eval, out.stdout.splitlines()))
    table = solve()
    for d in (1745, 1858):
        profile(d, table, exe, lines)
    assert next(lines, None) is None


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions")
    main()
