"""Cross-check the joint arithmetic prediction and the signed border at 54 trits."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import sys
from numerators import predict

BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE))
from divided.point import compute

M = 3**54


def main():
    if not __debug__:
        raise RuntimeError("assertions required")
    data = {}
    with redirect_stdout(StringIO()):
        ep, target, pair = compute(54, data)
    eq, (a,b,c), lam, (j,k), f = (data[key] for key in ("eq","H","lambda","J","c_F"))
    q = (a*eq**2 - 2*b*ep*eq + c*ep**2) % M
    # This is the arithmetic target for the local Artin test, not its evaluation.
    sq = pow(8*q * pow(lam*ep,-1,M), 2, M)
    assert sq == pow((ep*j+eq*k)*lam*pow(ep,-1,M),2,M)
    for line in (BASE/"reciprocity/replay.txt").read_text().splitlines()[2:]:
        n, power, expected = map(int, line.split())
        assert power == 3**n and sq % power == expected

    rows = (BASE/"numerators/signed.txt").read_text().splitlines()
    ap, am = map(int, rows[0].split()[1:])
    rp, rm = map(int, rows[1].split()[1:])
    joint = (ap+3*am) % M
    assert joint*ep % M == 2*target % M
    assert [ap, am] == pair == [2*rp % M, 2*rm % M]
    assert rp % 3 and ap*pow(rp,-1,M) % M == 2
    for t in range(27):
        n = 2*t+2
        assert (joint-predict(t)-2*3**n) % 3**min(54,n+1) == 0
    # Build G, X and the proposed null vector (-lambda J,1).
    def g(h,w):
        return (h-3*w*pow(f,-1,M))*pow(lam,-1,M) % M
    a,b,c = g(a,ep*ep),g(b,ep*eq),g(c,eq*eq)
    r,s = -2*ep,-2*eq
    d = (a*c-b*b) % M
    m = (c*r*r-2*b*r*s+a*s*s) % M
    assert d % 3 and m % 3 and 2*d % M == rp
    x,y = -r*ap % M,-s*ap % M
    i,j = -lam*j % M, -lam*k % M
    assert (i % 2187,j % 2187) == (993,1615)
    assert (a*i+b*j+x) % M == (b*i+c*j+y) % M == (x*i+y*j+16*d*m) % M == 0
    assert (x-4*d*r) % 3
    print("modulus", M)
    print("joint moment", joint, "combined pairing on P", target)
    print("C+(P), C+(Q)", x,y)
    print("border null vector",i,j,1)
    print("local square target",sq)
    print("joint correction verified t=0..25, t=26 through 54 trits only")
    print("u mod 3^54", ap*pow(rp,-1,M) % M)


if __name__ == "__main__":
    main()
