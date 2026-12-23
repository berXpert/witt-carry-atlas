"""Compare completed Artin results to the arithmetic prediction, after generation."""

import json
import sys
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

base = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(base))
from divided.point import compute

if not __debug__:
    raise SystemExit("assertions required")
rows = Path(sys.argv[1]).read_text().splitlines()
gp = Path(sys.argv[2]).read_text().splitlines()
assert json.loads(rows[1].split("coefficients ")[1]) == json.loads(gp[1].split(") ")[-1])
print("Independent series agree through degree 107 mod 3")
data = {}
with redirect_stdout(StringIO()):
    p, _, _ = compute(10, data)
(a, b, c), lam, q0 = data["H"], data["lambda"], data["eq"]
q = a * q0 * q0 - 2 * b * p * q0 + c * p * p
target = (8 * q * pow(lam * p, -1, 3**10)) ** 2
values = [int(line.split()[-1]) for line in rows if line.startswith("unique exponent")]
assert len(values) == 3
for n, x in enumerate(values, 1):
    m = 3**n
    assert x == target % m
    assert x * p * p % m == (8 * q * pow(lam, -1, m)) ** 2 % m
    print(
        "modulus",
        m,
        "Artin square",
        x,
        "regulator target",
        target % m,
        "auxiliary dual square",
        x * p * p % m,
    )
