"""Compare separately computed H and precursor leading terms."""
from collections import Counter
from pathlib import Path
import re

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parent
predicted = {}
for line in (root.parent / "beyond10/expected.txt").read_text().splitlines():
    w, s, *rest = line.split()
    if len(w) == 15 and w.isdigit():
        offset, lead = map(int, rest)
        v = w + ("0211022" if s == "1" else "0122011")
        first = int(w[0])
        predicted[v] = first, int(s), 19683 + offset, first * int(s) * lead % 3

actual = {}
for line in (root / "measured.txt").read_text().splitlines():
    v, *values = line.split()
    assert v not in actual
    actual[v] = tuple(map(int, values))
assert len(actual) == len(predicted) == 56
for v, row in predicted.items():
    assert actual[v] == row, (v, actual[v], row)
old = (root.parent / "beyond10/comparison.txt").read_text()
prior = re.findall(r"^\d+ (\d+)\nprecursor 170586 (-?\d+) 157464 (-?\d+)\nread through 35721\nJ and normalized leading \((\d+), (-?\d+)\)", old, re.M)
assert len(set(v for v, *_ in prior)) == 5
for v, a, b, j, lead in prior:
    assert actual[v] == (int(a)%3, int(b)%3, int(j), int(lead)%3)
print("prior", len(prior), "new", len(actual)-len(prior))
counts = Counter((j, lead) for _, _, j, lead in actual.values())
print("J +1 -1")
for j in sorted({j for j, _ in counts}):
    print(j, counts[j, 1], counts[j, 2])
d = 1134 * 729
assert 122*d == 5103*19764
print("record requires", 19764, "shortfall", 19764-max(j for j, _ in counts))
