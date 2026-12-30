"""Check the extra restart weight in the derivative calculation."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from recheck.windows import Poly, variable, divided, delta, kernel


def restart():
    # Variables stand for arbitrary series at the indicated lower bounds.
    Poly.cap = 21
    X, Y = variable('X', 2), variable('Y', 6)
    x = X**3 + X**4 + variable('ex', 9)
    R = (Y**3 - divided(1, 1, Y, 21) - divided(1, 0, x, 21)
         - delta(1, 0, X, 21) + x**2).jet(21)
    assert R == Y**3
    print('R = Y^3 below 21')

    # Derivative weights have a common additional shift a.
    Poly.cap = 88
    Z, dZ = variable('Z', 1), variable('dZ', 0)
    X = -Z**2 + variable('eX', 3)
    U0 = Z*dZ + variable('e0', 2)
    x = (X**3+X**4).jet(9) + variable('ex', 9)
    y = -x**2 + variable('R', 18)
    z = (x**3).jet(27) + variable('ez', 27)
    t = (z**2).jet(45) + variable('et', 45)
    def K(j, u, end):
        return kernel(1, j, u, end)
    U1 = (K(1, X, 10)*U0 + K(2, Z, 10)*dZ).jet(10) + variable('e1', 10)
    H1 = (K(2, X, 22)*U0).jet(22) + variable('f1', 22)
    assert (H1-x**2*U1).jet(22) == {}
    V1 = (K(0, x, 22)*U1 + H1).jet(22) + variable('g1', 22)
    assert (V1-x*U1).jet(22) == {}
    U2 = (K(1, x, 34)*U1 + K(0, y, 34)*V1).jet(34) + variable('e2', 34)
    assert (U2-(x*variable('R', 18)-x**4)*U1).jet(34) == {}
    V2 = (K(0, z, 52)*U2 + K(1, y, 52)*V1).jet(52) + variable('f2', 52)
    assert (V2-z*U2+x**7*U1).jet(52) == {}
    for b in (-1, 1):
        U3 = (K(1, z, 88)*U2 + kernel(b, 0, t, 88)*V2).jet(88)
        factor = -x**4*variable('R', 18) if b == 1 else x**7
        assert U3 == (z**2*factor*U1).jet(88)
    print('V1, U2, V2, both U3 checked below a + (22, 34, 52, 88)B')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('enable assertions')
    restart()
