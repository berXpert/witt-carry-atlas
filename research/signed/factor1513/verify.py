"""Check elementary local controls, old low digits and both implementations."""
from ast import literal_eval
from pathlib import Path
from height import P, S, U, V, d, phi, add, m

base = Path(__file__).resolve().parent


def verify():
    assert d == 17*89 and d % 8 == 1
    assert all(pow(-1,(p-1)//2,p) == 1 for p in (17,89))
    assert P[0] == -17*8**2 and S[0] == -35**2
    assert phi(P) == U and phi(S) == add(4*d*d,V,V)
    assert V[0].numerator % 4 == 2 and V[0].denominator % 2 == 1
    assert phi(S)[0].numerator % 2 == 0 and phi(S)[0].denominator % 2 == 1
    assert not any((3*r-s*s)%4 == (4*d*d+3*r*r)%8 == 0
                   for r in range(8) for s in range(4))
    a, b, c = (base/"comparison.txt").read_text().splitlines()
    A = literal_eval(a.split(" = ")[1])
    local = literal_eval(b.split(" = ")[1])
    assert local == [[2,[2,4,4],4,4], [1,[4,4,4],2,16]]
    h = (base/"points.txt").read_text().splitlines()
    R = literal_eval(h[-1].split(" = ")[1])
    assert all(0 <= t < m for t in A+R)
    assert R[0]%3 and R[1]%9 == 3
    delta = (A[0]*R[1]-A[1]*R[0]) % m
    u = [A[0]*pow(R[0],-1,m)%m, (A[1]//3)*pow(R[1]//3,-1,m//3)%(m//3)]
    assert [A,R,delta,u] == literal_eval(c.split(" = ")[1])
    assert delta == 0 and u == [16,16] and A == [16*r%m for r in R]
    assert (A[0]-4*R[0])%9 != 0
    old, = (literal_eval(line.split("] [[")[0]+"]") for line in
            (base.parent/"unit-tests/replay.txt").read_text().splitlines()
            if line.startswith("[1513,"))
    assert old[1] == 4 and old[3:5] == [[x%729 for x in row] for row in (A,R)]
    assert old[8] == 16*old[7]%729
    print("E1513 and isogenous regulator agree, scalar 16 modulo 3^27.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    verify()
