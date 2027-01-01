"""Verify independent prefix coverage and agreement for the extremal base mask."""

import argparse
from collections import Counter
from hashlib import sha256
from pathlib import Path

MASK = "ss0s0ss0s0ssssssss"


def rows(path, n):
    raw = path.read_bytes()
    print(sha256(raw).hexdigest(), path.name)
    result = {}
    for line in raw.decode("ascii").splitlines():
        w, *entries = line.split()
        assert len(entries) == n and w not in result
        result[w] = tuple(map(int, entries))
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("formal", type=Path)
    p.add_argument("actual", type=Path, nargs="?")
    p.add_argument(
        "--census", type=Path, help="formal breadth-first table through depth 13"
    )
    args = p.parse_args()
    expected = {"-"}
    frontier = [""]
    for c in MASK:
        frontier = [w + d for w in frontier for d in ("12" if c == "s" else "0")]
        expected.update(frontier)
    assert len(expected) == 32875 and len(frontier) == 16384
    f = rows(args.formal, 1)
    assert set(f) == expected and f["-"] == (1,) and min(f.values())[0] > 0
    if args.census:
        partial = {w: v[0] for w, v in f.items() if len(w) <= 13}
        with args.census.open() as h:
            for line in h:
                w, k = line.split()
                if w in partial:
                    assert int(k) == partial.pop(w)
        assert not partial
    orders = Counter(f[w][0] for w in frontier)
    assert (min(orders), max(orders), len(orders)) == (6912, 14616, 18)
    print(
        len(f),
        "formal stops,",
        len(frontier),
        "complete words,",
        len(orders),
        "terminal orders",
    )
    if args.actual:
        r = rows(args.actual, 2)
        assert set(r) == expected
        for w, (k,) in f.items():
            assert r[w] == (10 * k, 8 * k), (w, k, r[w])
        print("all", len(r), "raw pairs agree with (10f, 8f)")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main()
