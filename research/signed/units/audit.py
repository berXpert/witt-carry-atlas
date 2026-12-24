"""Cross-check both calculations and the prior quartics on E386 and E731."""
from ast import literal_eval
from pathlib import Path

base = Path(__file__).resolve().parent


def rows(name):
    return [literal_eval(line) for line in (base / name).read_text().splitlines()]


def quotient(x, y, m):
    return x * pow(y, -1, m) % m


def main():
    anchor, higher = rows("anchor.txt"), rows("higher.txt")
    assert [r[0] for r in anchor] == [731, 386]
    assert [r[0] for r in higher] == [386, 731]
    for d, h, row, tau, m, (a, b, c, s, t, w), (v, alt, q, r) in anchor:
        i = (2*h + 3) % 3  # H+/2 = h/2 + 3/8
        assert sum(row) == 0 and row[(i+1) % 3] == row[(i+2) % 3]
        assert 27*tau == row[i]-row[(i+1) % 3]
        assert (a+s-tau) % 3 == 0 and v == ((a+s-tau)//3-t+3*w) % m
        assert alt == quotient(a*c, b, m)
        assert q == quotient(v-alt, b, m) != 0
        assert r == quotient(-q*b, s, m)
        assert quotient(t-quotient(s*c, b, 3), b, 3) == 1
        high, = [u for u in higher if u[0] == d]
        _, k, v9, alt9, ratio, gap, q5, (l3, l2, l1, l0), y, z = high
        assert v9 % m == v and alt9 % m == alt and q5 % m == q
        assert ratio == quotient(v9, alt9, 3**9)
        assert gap == (v9-alt9) % (3**9)
        assert l0 == 0 and l1 % m == quotient(s, b, m)
        assert l2 % 27 == 9 and l3 % 81 == 0
        assert y % m == r and (2*z) % m == r
        assert (q5+l1*y+l2*y**2+l3*y**3) % 243 == 0
        assert (q5+2*l1*z+3*l2*z**2+4*l3*z**3) % 243 == 0
        n = 3 if d == 386 else 2
        assert 9*y % (3**n) == 0 and 9*y % (3**(n+1)) != 0
        assert 9*(y-2*z) % (3**(2*n+1)) == (-quotient(81*z*z, l1, 3**(2*n+1))) % (3**(2*n+1))
        line, = [line for line in (base.parent / "quartic/replay.txt").read_text().splitlines()
                 if line.startswith(f"[{d},")]
        _, k0, H, A, R, _, C, D, Q, _ = literal_eval(line.split("] [[")[0] + "]")
        assert k0 == k and (4*H[0]-4*h-3) % 729 == 0
        assert C[0] == 9*v9 % 729
        assert gap % 81 == quotient(D//9, R[1], 81) == quotient(Q//9, A[1], 81)
        assert D % 9 == Q % 9 == 0
        print(f"{d}: unit ratio {ratio} mod 19683, extra zero and critical point at valuation {n}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    main()
