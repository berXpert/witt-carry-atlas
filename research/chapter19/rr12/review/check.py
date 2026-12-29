"""Check the thirteen RR12 witnesses directly against RR8, without a basis."""
from argparse import ArgumentParser
from itertools import combinations_with_replacement, product
from math import prod
from pathlib import Path

if not __debug__:
    raise RuntimeError("enable assertions")

root = Path(__file__).resolve().parents[2]


def audit(path):
    grid = {}
    for line in (root / "rr8/image/rows.txt").read_text().splitlines():
        key, depth, _, _ = line.split()
        assert len(key) == 30 and set(key) <= set("012") and key not in grid
        grid[key] = int(depth) == 32808
    assert len(grid) == 26376 and sum(grid.values()) == 26244

    directions = [v for v in product(range(3), repeat=3) if next(filter(bool, v), 0) == 1]
    rows = path.read_text().splitlines()
    assert len(rows) == len(directions) == 13
    count = 0
    print("ABC R G total")
    for n, (direction, line) in enumerate(zip(directions, rows), 1):
        weights = {}
        for token in line.split():
            key, w = token.split(":")
            assert key in grid and key not in weights and w in ("1", "2"), (n, token)
            weights[key] = int(w)
        points = [(tuple(map(int, key)), w) for key, w in weights.items()]
        residual = [(p, w) for key, (p, w) in zip(weights, points) if not grid[key]]
        # RR8 U offsets 0, 9, 27 are columns 5, 8, 14 counting from zero.
        triple = tuple(sum(w * prod(p[i] for i in term) for p, w in residual) % 3
                       for term in [(8, 14, 14), (8, 14), (5, 14)])
        assert triple == direction, (n, triple, direction)
        for degree in range(4):
            for term in combinations_with_replacement(range(30), degree):
                moment = sum(w * prod(p[i] for i in term) for p, w in points)
                assert moment % 3 == 0, (n, term, moment % 3)
                count += 1
        print("".join(map(str, triple)), len(residual), len(points) - len(residual), len(points))
    assert count == 13 * 5456
    print(count, "vanishing moments")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("rows", type=Path, nargs="?", default=root / "rr12/rows.txt")
    audit(parser.parse_args().rows)
