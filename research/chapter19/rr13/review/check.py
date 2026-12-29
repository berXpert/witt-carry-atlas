"""Audit all projective combinations independently of the RR13 generator."""
from argparse import ArgumentParser
from collections import Counter
from itertools import product
from pathlib import Path
from runpy import run_path
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("enable assertions")

root = Path(__file__).resolve().parents[2]
rr12 = root / "rr12"


def parse(line):
    row = {}
    for token in line.split():
        key, w = token.split(":")
        assert key not in row and w in ("1", "2")
        row[key] = int(w)
    return row


def dot(a, b):
    return sum(x*y for x, y in zip(a, b)) % 3


def audit(path):
    rows = [parse(line) for line in path.read_text().splitlines()]
    assert len(rows) == 3
    sites = sorted(set().union(*rows))
    columns = {p: tuple(row.get(p, 0) for row in rows) for p in sites}
    vectors = list(product(range(3), repeat=3))[1:]
    directions = [v for v in vectors if next(filter(bool, v)) == 1]
    assert len(directions) == 13
    assert all(sum(bool(dot(v, w)) for v in directions) == 9 for w in vectors)

    table = (rr12 / "bounds/expected.txt").read_text().splitlines()
    costs = {tuple(map(int, k)): int(c) for k, r, g, c in
             (line.split() for line in table if line[:3].isdigit())}
    assert set(costs) == set(directions)
    lower = sum(costs.values())
    assert lower == 327
    assert 9*(len(sites)-1) < lower <= 9*len(sites)
    print("minimum incidences", lower, "union", len(sites))

    incidence = Counter()
    combinations = []
    for v in directions:
        row = {p: dot(v, col) for p, col in columns.items() if dot(v, col)}
        incidence.update(row.keys())
        assert len(row) >= costs[v]
        combinations.append(" ".join(f"{key}:{w}" for key, w in row.items()))
    assert incidence == Counter({p: 9 for p in sites})
    print("incidences", sum(incidence.values()), "excess", sum(incidence.values())-lower)
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / "combinations.txt"
        path.write_text("\n".join(combinations)+"\n")
        run_path(str(rr12 / "review/check.py"))["audit"](path)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("rows", nargs="?", type=Path, default=root / "rr13/rows.txt")
    audit(parser.parse_args().rows)
