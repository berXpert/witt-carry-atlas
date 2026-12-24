"""Compare independently computed residues at the stated precision."""
from ast import literal_eval
from pathlib import Path

base = Path(__file__).resolve().parent


def verify():
    h = (base / "points.txt").read_text().splitlines()
    r = literal_eval(next(row.split(" = ")[1] for row in h if row.startswith("signed regulator")))
    p, q, s, t = (base / "comparison.txt").read_text().splitlines()
    a = literal_eval(p.split(" = ")[1])
    analytic, regulator = q.split(" A ")[1].split(" R ")
    assert a == literal_eval(analytic) and r == literal_eval(regulator)
    m = 3**27
    assert [v % 729 for v in a] == [207, 276]
    assert all(0 <= v < m for v in a+r)
    assert a[0] % 27 == 18 and a[1] % 9 == 6
    assert (a[0]*r[1]-a[1]*r[0]) % (3*m) == int(s.split(" = ")[1]) == 0
    ratios = [a[i]//d * pow(r[i]//d, -1, m//d) % (m//d) for i, d in enumerate((9, 3))]
    assert ratios == literal_eval(t.split(" = ")[1]) == [4, 4]
    # Shifting a single coordinate at the input cutoff can lose the next trit.
    assert ((a[0]+m)*r[1]-a[1]*r[0]) % (9*m) != 0


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    verify()
