"""Compare the independent local and rational outputs after all computations."""

import json
import sys
from pathlib import Path

if not __debug__:
    raise SystemExit("assertions required")
folder = Path(__file__).resolve().parent
base = folder.parent


def values(name, tag):
    return [
        int(row.split()[2])
        for row in (folder / name).read_text().splitlines()
        if row.startswith(tag + " ")
    ]


j = [1] + values("local.txt", "unique exponent")
k = [2] + values("odd.txt", "unsmoothed exponent")
assert j[1:] == values("odd.txt", "unique exponent")
action = [
    int(row.split()[-1]) for row in (folder / "exact.txt").read_text().splitlines()
]
strict = [
    int(row.split()[-1])
    for row in (base / "triplication/strict.txt").read_text().splitlines()[2:7]
]
assert len(j) == len(k) == len(action) == len(strict) == 5
for r in range(1, 6):
    m = 3**r
    i = r - 1
    assert 20 * k[i] % m == j[i] == strict[i]
    assert pow(-2, k[i], 3 * m) == action[i]
    assert pow(j[i] * pow(1360, -1, m), 2, m) == pow(k[i] * pow(68, -1, m), 2, m)
    if i:
        assert (j[i] + j[i - 1]) % (m // 3) == 0
    print("m", m, "j", j[i], "k", k[i], "denominator action", action[i], "ok")
    if i and len(sys.argv) > 1:
        name = f"norm{i}.json"
        store = base / ("triplication" if i == 4 else "strictnorm") / name
        child = Path(sys.argv[1]) / f"child{r}"
        assert json.loads(store.read_text()) == json.loads(
            child.read_text().splitlines()[-1]
        )
