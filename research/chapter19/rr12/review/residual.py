"""Cross-check the residual lower bound by restriction of linear forms."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("enable assertions")

with redirect_stdout(StringIO()):
    data = run_path(str(Path(__file__).resolve().parents[2]/"rr11/review/check.py"))
points = data["R"]
space = list(data["span"].values())
assert len(space) == 61
rank, pair = data["rank"], data["pair"]
A = [pair(v, data["readings"][0]) for v in space]
Du2 = [p[5]*p[14]**2 for p in points]
assert all(pair(v, Du2) == 0 for v in space)
seconds = [[pair(v, [u*p[14] for u, p in zip(first, points)]) for v in space]
           for first in data["moments"]]
patterns = {tuple(i for i, m in enumerate(word[:-2]) if m == 0)
            for word in data["words"] if word[-1] != 0}
assert len(patterns) == 9
for inactive in patterns:
    assert len(inactive) == 6
    forms = [seconds[i] for i in inactive]
    assert rank(forms) == rank(forms + [A])
print("9 inactive sets force an additional nonzero second moment when A,C are nonzero")
