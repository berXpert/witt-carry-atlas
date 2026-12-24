"""One row per curve. Exact orders and strict lower bounds stay separate."""
import csv
from functools import lru_cache
from json import loads
from pathlib import Path
from subprocess import run
import sys

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parent / "atlas"))
from audit import kernel, moment, path, solve


def data(name, prefix):
    for line in (root.parent / name / "replay.txt").read_text().splitlines():
        if line.startswith(prefix):
            yield loads(line[line.index("["):])


def local(gp):
    commands = (root / "proofs.gp").read_text() + "\n"
    pairs = list(data("hessepair", "k, j, s, A, B, signed degree"))
    triples = list(data("fixedrank", "l p q r, shift, layer, lower bound"))
    assert (len(pairs), len(triples)) == (7, 11)
    for k, j, s, a, b, d in pairs:
        assert s == 2 * 3**k * j and d == weight(a) + weight(b)
        commands += f"pair({s});\n"
    for ell, p, q, r, h, *_ in triples:
        assert h == weight(ell)
        commands += f"triple({ell},{p},{q},{r});\n"
    result = run([gp, "-fq", "-s", "512M"], input=commands+"quit\n",
                 text=True, capture_output=True)
    if result.returncode or result.stderr:
        raise RuntimeError(result.stdout + result.stderr)
    return [loads(line) for line in result.stdout.splitlines()]


def weight(p):
    h = 1
    while (p*p-1) % (9*h) == 0:
        h *= 3
    return h


def degrees(n):
    N = 3**n
    b = (N-2+(-1)**n)//4
    return b, N-1-b


@lru_cache(None)
def old(d, odd):
    # Small raw row, paired-symbol convention up to a 3-unit.
    n = 3 if odd else 4
    m = 3**(n+1)
    D, weights = kernel(d) if d != 1 else (1, [(0, 1)])
    row = [sum(w*sum(table[i] for i in path(a*D+u*m, m*D)) for u, w in weights)
           for a in (pow(4, i, m) for i in range(m//3))]
    b, prec = degrees(n)
    for j in range(m//3-1):
        c = moment(row, j) % 3
        if c:
            assert b <= j < b+prec
            return j-b, c * (-1)**(n//2+1) % 3
    raise ValueError((d, n))


def order(d, odd, factors):
    degree, trit = old(d, odd)
    for p, sign, v in factors:
        assert v % 3 == 0
        if sign < 0:
            trit *= 2
        else:
            h = weight(p)
            # Solve j/h mod 3 from p = ±4^j mod 9h. No long row is needed.
            a, = [a for a in (1, 2) if pow(4, h*a, 9*h) in (p % (9*h), -p % (9*h))]
            degree += h
            trit *= a
    n = 1 if odd else 2
    while degrees(n)[1] <= degree:
        n += 2
    b, prec = degrees(n)
    assert trit % 3 and b+degree < 3**n-1
    return degree, n, b+degree, prec, trit % 3


def items(values):
    return " ".join(map(str, values))


def pencil(params, rank, bad, factors):
    a, b, d = params
    S = sorted(p for p, sign, v in factors if sign == 1 and v % 3 == 0)
    largest = max(S, key=lambda p: (weight(p), p))
    H = sum(map(weight, S))
    plus, minus = [order(d, odd, factors) for odd in [True, False]]
    lp, lm = plus[0], minus[0]
    assert lp-H == old(d, True)[0] and lm-H == old(d, False)[0]
    assert lp % 2 == lm % 2 == rank % 2
    return ["Hesse", items(params), rank, "exact", items(S), "", H, lp, lm, lp-H, lm-H,
            largest, items(p for p in S if p != largest), weight(largest),
            lp-weight(largest), lm-weight(largest), items(bad),
            items(f"{p}/{sign}/{v}" for p, sign, v in factors), *plus[1:], *minus[1:]]


def triple(params, signs):
    ell, p, q, r = params
    h = weight(ell)
    assert signs[1] == 1 and signs[3] == 0 and signs[2] == -signs[4]
    places = [(v, z, t) for v, z, t in zip([2, ell, p, q, r], signs, [2, 3, 1, 3, 2]) if z]
    assert [v for v, z, t in places if z == 1 and t % 3 == 0] == [ell]
    return ["triple", items(params), 2, "lower", ell, "", h, h+1, h+1, 1, 1,
            ell, "", h, 1, 1, q, items(f"{p}/{z}/{v}" for p, z, v in places), *([""]*8)]


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions")
    table = solve()
    rows = local(sys.argv[1])
    assert [sum(x[0] == i for x in rows) for i in range(4)] == [4, 18, 11, 6]
    w = csv.writer(sys.stdout, lineterminator="\n")
    w.writerow("family parameters rank status S other_eligible H plus minus excess_plus excess_minus "
               "single other_for_single h_single excess_single_plus excess_single_minus additive "
               "mult_prime/sign/vmin n_plus raw_plus D_plus unit_plus n_minus raw_minus D_minus unit_minus".split())
    for kind, *record in rows:
        if kind == 1:
            w.writerow(pencil(*record))
        elif kind == 2:
            w.writerow(triple(*record))
        else:
            print("rank test" if kind == 0 else "base change", record[0], file=sys.stderr)
