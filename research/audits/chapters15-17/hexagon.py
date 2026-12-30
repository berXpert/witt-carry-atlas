"""Check the geometry inputs, or regenerate the five-digit flag search input."""
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "chapter15" / "review"))
from check import order, response


def rank(rows, start, end, first):
    """Rank modulo three for a cyclic triple versus the other digits and output."""
    blocks = {}
    for word, row in rows.items():
        rotated = word[first:] + word[:first]
        blocks.setdefault(rotated[:3], {})[rotated[3:]] = row[start:end+1]
    basis = {}
    for block in blocks.values():
        v = list(b"".join(block[t] for t in sorted(block)))
        for i in range(len(v)):
            x = v[i]
            if x and i not in basis:
                basis[i] = [(x*y) % 3 for y in v]
                break
            if x:
                v = [(a-x*b) % 3 for a, b in zip(v, basis[i])]
    return len(basis)


def geometry():
    words = map("".join, product("012", repeat=6))
    rows = {w: bytes(response(w)) for w in words}
    assert len(rows) == 729 and all(len(row) == 2187 for row in rows.values())
    for start, end, expected, first, deficient in [
        (2, 18, 352, 4, 26), (2, 19, 365, 5, 25), (2, 20, 393, 5, 26),
        (172, 181, 729, 3, 25)
    ]:
        count = len({row[start:end+1] for row in rows.values()})
        ranks = [rank(rows, start, end, j) for j in range(6)]
        print(start, end, count, ranks)
        target = [27]*6
        target[first] = deficient
        if end == 18:
            target[5] = 25
        assert count == expected and ranks == target
    # Any shorter injective interval could be extended to width nine.
    for a in range(2187-9+1):
        assert len({row[a:a+9] for row in rows.values()}) < 729
    print("All 2179 width-nine windows have a collision")


def search_input():
    positive = 0
    for w in map("".join, product("012", repeat=5)):
        flag = int(order(response(w+"1")) != order(response(w+"2")))
        positive += flag
        print(flag, *response(w))
    assert positive == 86 and positive*(243-positive) == 13502


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    if sys.argv[1:] == ["--rows"]:
        search_input()
    elif len(sys.argv) == 1:
        geometry()
    else:
        raise SystemExit("Expected no arguments or --rows")
