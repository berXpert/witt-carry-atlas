"""Audit the two saved split tests using strict coordinates and signed reductions."""

from pathlib import Path
import ast
import sys

base = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(base))
from triplication.strict import strict_pair, log_coordinate

if not __debug__:
    raise SystemExit("assertions required")


def audit(folder, p, n):
    lines = (base / folder / "replay.txt").read_text().splitlines()
    assert len(lines) == 2 * n
    results = []
    for r in range(1, n + 1):
        m = 3**r
        row, details = lines[2 * r - 2 : 2 * r]
        level, count, u, v, c0, c1 = map(int, row.split())
        assert level == r and count == 2 * m * m and (c0, c1) == (1, 1)
        matrix, values = details.split("] ", 1)
        M = ast.literal_eval(matrix + "]")
        A, C, k, j = map(int, values.split(" (")[0].split())
        x = log_coordinate(145, 12, r)
        a = log_coordinate(353, 60, r) * pow(x, -1, m) % m
        X, z = strict_pair(a, 3 * m)
        c = 4 * ((-1) ** r * 17 * x * pow(256, -1, m) % m)
        assert z == 0 and pow(-2, k, 3 * m) == pow(X, 256 * c, 3 * m)
        assert k == (A + a * C) % m and 20 * k % m == j
        # Strict line membership, using the same scalar on both rows.
        for U, (P, Q) in zip((u, v), M, strict=True):
            for symbol in (U, P, Q):
                assert pow(symbol, m, p) == 1
            S = Q * pow(P, -a, p) % p
            assert U * pow(P, k, p) * pow(S, C, p) % p == 1
        # No nonzero order-three combination lies in the matrix kernel.
        for i in range(3):
            for t in range(3):
                if i or t:
                    assert any(pow(P**i * Q**t, m // 3, p) != 1 for P, Q in M)
        if results:
            assert all(
                (z + w) % (m // 3) == 0
                for z, w in zip((A, C, k, j), results[-1], strict=True)
            )
        results.append((A, C, k, j))
    print(
        "prime",
        p,
        "level",
        n,
        "A C k j",
        *results[-1],
        "square",
        pow(k * pow(68, -1, m), 2, m),
        "action",
        pow(-2, k, 3 * m),
    )
    return results


eight = audit("density", 26344908181, 8)
nine = audit("ninth", 27894039013, 9)
assert eight == nine[:8]
print("Both coefficient pairs and exponents agree through level eight.")
