"""Recompute the two Bernardi determinant coordinates at the rational points."""
from fractions import Fraction as Q
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "unit-tests"))
from heights import h, height

if not __debug__:
    raise SystemExit("enable assertions")


def order(z):
    assert z
    n = 0
    while z % 3 == 0:
        z //= 3
        n += 1
    return n


def compare(d, p, q):
    h.A = -d*d
    (l, a), (t, c), (_, f) = map(height, (p, q, h.add(p, q)))
    b = (f-a-c)*pow(2, -1, h.M) % h.M
    B = (a*c-b*b) % h.M
    Z = (2*b*l*t-c*l*l-a*t*t) % h.M
    print(d, "B, Z modulo", h.M, B, Z, "valuations", order(B), order(Z))
    assert (order(B), order(Z)) == ((5,5) if d==424099 else (4,4))
    print("minimum", min(order(B)-2, order(Z)-3))


compare(424099, (Q(-2223,4), Q(79982799,8)), (Q(13375073,16), Q(42152786577,64)))
compare(119323, (Q(-240781713216991753870859,3364290649497755747025),
                 Q(196983270765986177918918100594049576064,195137287052485229181873179753625)),
        (Q(551440506655806862615389321691505249164896025,4619148011520089441281496048137057764496),
         Q(-405106093509556956957603541700218576837709649963287826522786757245,313937227023822571236856198346422310912860639934028171300544)))
