"""RR12. Project all cubic tests to bucket moments using the RR11 basis."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("enable assertions")

with redirect_stdout(StringIO()):
    rr = run_path(str(Path(__file__).resolve().parents[2]/'rr11/review/check.py'))
R, G = rr['R'], rr['G']
buckets, words = rr['B'], rr['words']
assert len(words) == 27
assert all(p[0] == p[15] and p[1] == -p[0] % 3 and p[5] != p[22] for p in G)
assert all(p[1] == p[22] == 0 and p[8] == (p[0]-p[15])*p[20]**2 % 3 for p in R)
assert all(b == (p[0], p[15], p[20]) or p[0] == p[15] == b[0] and b[1:] == (0, 0)
           for p, b in zip(R, rr['buckets']))

# Moments for x = 1. Negate both key and value in the other half.
def moment(x, s, w, b, c, k):
    if not s:
        return 0
    return (k*x + c*w if s == x else -b*x - c*w) % 3


def pattern(b, c, k):
    return tuple(moment(*key, b, c, k) for key in buckets) + (b, c)


# D = U0 on R. Verify D*q and q = U9 are bucket constants, including
# depth 32814, and that D*q is even under bucket negation.
dq = {}
for p, key in zip(R, rr['buckets']):
    assert dq.setdefault(key, (p[5]*p[8] % 3, p[8])) == (p[5]*p[8] % 3, p[8])
for key, value in dq.items():
    assert dq[tuple(-i % 3 for i in key)] == (value[0], -value[1] % 3)

F = range(3)
assert words == {pattern(*t) for t in product(F, repeat=3)}
print('27 projected words, moments checked in all 14 buckets')
print('ABC  residual  grid  lower')
for a, b, c in product(F, repeat=3):
    if next((t for t in (a,b,c) if t), 0) != 1:
        continue
    n = min(sum(map(bool, pattern(b,c,k)[:-2])) for k in F)
    extra = 3 if a and not b else 0
    r = 2*n + extra
    g = 11 if a and c and not b else 8 if b or c else 0
    # A alone also has the general nonplane support bound of RR11.
    lower = max(15, r+g)
    print(f'{a}{b}{c}  {r:8d}  {g:4d}  {lower:5d}')
