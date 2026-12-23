"""Compare three separately generated sparse norm vectors, including implicit zeros."""

import json
import sys
from pathlib import Path

if not __debug__:
    raise SystemExit("assertions required")
base = Path(__file__).resolve().parents[1]
for n in range(1, 4):
    N = 3**n
    e = 8 * N * N
    rows, hilbert, height = (
        json.loads((folder / f"norm{n}.json").read_text())
        for folder in (Path(sys.argv[1]), base / "hilbert", base / "strictnorm")
    )
    assert rows == hilbert == height
    assert all(
        1 <= int(m) < 3 * e // 2 and int(m) % 3 and v in (1, 2) for m, v in rows.items()
    )
    first = min(map(int, rows))
    assert first == 3 * N * N + 7 * N + 1
    print(
        "N",
        N,
        "matching rows",
        e,
        "nonzero",
        len(rows),
        "first",
        first,
        "top",
        rows.get(str(3 * e // 2 - 1), 0),
    )
