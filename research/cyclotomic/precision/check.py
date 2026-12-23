"""13.8. Check strict height, stream transport, and synthetic counterexamples."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from fricke import extract
from heights.bernardi import P_POINT, Q_POINT, add, evaluate, M

K = 24


def strict():
    l, a = evaluate(P_POINT, 4)[:2]
    t, d = evaluate(Q_POINT, 4)[:2]
    twice_b = evaluate(add(P_POINT, Q_POINT), 4)[1] - a - d
    b = twice_b * pow(2, -1, M) % M
    assert [i % 9 for i in (l, t, a, b, d)] == [6, 6, 0, 3, 3]
    # (t,-l)/3 spans the strict line. Check the pairing on the unscaled vector.
    h = (t*t*a - 2*t*l*b + l*l*d) % M
    assert h % 81 == 54 and (a*d-b*b) % 27 == 18
    print("strict form on (t,-l)/3 mod 9", h//9 % 9)


def transport(A, R):
    assert all(0 <= u < 3**K for u in A+R)
    assert [u % 3 for u in A+R] == [2, 0, 1, 0]
    print("n carry next-minus-analytic next-minus-regulator")
    for n in range(1, K+1):
        m = 3**n
        a, b, x, y = (u % m for u in A+R)
        c, rem = divmod(a*y-b*x, m)
        assert rem == 0
        assert a*pow(x, -1, m) % m == 2 and b == 2*y % m
        if n == K:
            break
        i, j, k, s = (u//m % 3 for u in A+R)
        assert j == (c+2*s) % 3
        num = c + i*y + a*s - j*x - b*k + m*(i*s-j*k)
        assert num % 3 == 0
        aa, bb, xx, yy = (u % (3*m) for u in A+R)
        assert num//3 == (aa*yy-bb*xx)//(3*m)
        print(n, c, j, s)
    alt = (2*m-1)**2
    assert (alt-1) % m == 0 and (alt-1) % (3*m)
    print("modulus", m, "scalar 2, first compatible odd square > 1", alt)


def synthetic(n, cutoff, h):
    """Coefficients in Z[Y]/(Y^(3^n)-1) of e_n B_n times the perturbation."""
    size = 3**n
    if n % 2:
        return [0]*size
    even = [3**i for i in range(1, 2*cutoff, 2)]
    odd = [3**i for i in range(0, n, 2)]
    shift = (h*pow(2, -1, size)+pow(8, -1, size)-sum(even)) % size
    row = [0]*size
    for offset, coeff in [(-1, 1), (0, -2), (1, 1)]:
        row[(shift+offset) % size] = coeff * (-1)**(n//2+1)
    for d in odd+even:
        row = [v+row[(j-d) % size]+row[(j-2*d) % size] for j, v in enumerate(row)]
    return row


def perturbation(A, R):
    archive = json.loads((HERE.parent / "vela/theta.json").read_text())
    for cutoff in range(1, 4):
        rows = [[0]]
        for n in range(1, 2*cutoff+3):
            size = 3**n
            h = next(j for j in range(size)
                     if 18496*pow(4, j, 3*size) % (3*size) in (1, 3*size-1))
            row = synthetic(n, cutoff, h)
            rows.append(row)
            assert all(r == row[(h-j) % size] for j, r in enumerate(row))
            assert sum(row) == 0
            if n >= 2:
                assert [sum(row[j::size//3]) for j in range(size//3)] == [
                    -v for v in rows[n-2]]*3
            original = archive[str(n)]
            altered = [u+v for u, v in zip(original, row)]
            expected = A[(n+1) % 2]
            if n == 2*cutoff+2:
                expected += 3**cutoff
            else:
                assert not any(row)
            assert extract(n, altered)[-1] == expected % 3**((n+1)//2)
        m = 3**cutoff
        assert (A[0]*R[1]-expected*R[0]) % (3*m) == 2*m
        print("retained layers", 2*cutoff, "first failing modulus", 3*m)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions required")
    strict()
    A, R = json.loads((HERE / "extended.json").read_text())
    reg, analytic = json.loads((HERE.parent / "regulators/pari.json").read_text())
    assert [u % 3**10 for u in A+R] == analytic+reg[-1]
    transport(A, R)
    perturbation(A, R)
