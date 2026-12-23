"""Check the completed local exponents against earlier tests and the height."""

import sys
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

base = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(base))
from divided.point import compute

if not __debug__:
    raise SystemExit("assertions required")
rows = [
    line.split()
    for line in Path(sys.argv[1]).read_text().splitlines()
    if line.startswith("final candidates")
]
old = [
    line.split()
    for line in (base / "local/replay.txt").read_text().splitlines()
    if line.startswith("unique exponent")
]
assert len(rows) == 4 and len(old) == 3
data = {}
with redirect_stdout(StringIO()):
    p, _, _ = compute(10, data)
(a, b, c), lam, v = data["H"], data["lambda"], data["eq"]
q = a * v * v - 2 * b * p * v + c * p * p
beta = 1360 * 8 * q * pow(lam * p, -1, 3**10)
previous = 0
for n, row in enumerate(rows, 1):
    N = 3**n
    j, square = int(row[-3]), int(row[-1])
    if n <= 3:
        assert (j, square) == (int(old[n - 1][2]), int(old[n - 1][-1]))
    assert square == pow(j * pow(1360, -1, N), 2, N)
    assert j == (-1) ** n * beta % N
    assert (j + previous) % (N // 3) == 0
    carry = (j + previous) // (N // 3) % 3
    print(
        "N",
        N,
        "j",
        j,
        "signed height",
        (-1) ** n * beta % N,
        "square",
        square,
        "carry",
        carry if n > 1 else "-",
    )
    previous = j
