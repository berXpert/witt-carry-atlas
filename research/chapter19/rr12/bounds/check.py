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


def vanishing(p, alpha):
    x, s, w, d, u = p[0], p[15], p[20], p[5], p[14]
    q = p[8] - alpha*d
    correction = (1-alpha**2)*(x-s) - alpha*w*(s != x)
    assert (p[8] - correction - x*(s != x and (w+alpha*x)%3 == 0))%3 == 0
    return (w*(s != x)*u*u, d*u*u, q, x*q, d*q, q*q, x*q*q,
            d*q*q, x*q*u, q*q*u, d*q*u)


F = range(3)
for alpha in F:
    columns = list(zip(*(vanishing(p, alpha) for p in R)))
    assert all(not any(rr['values'](v, columns)) for v in rr['span'].values())
print('11 residual identities checked on 61 basis rows for each of 3 shifts')
assert words == {pattern(*t) for t in product(F, repeat=3)}
print('27 projected words, moments checked in all 14 buckets')
print('ABC  residual  grid  lower')
for a, b, c in product(F, repeat=3):
    if next((t for t in (a,b,c) if t), 0) != 1:
        continue
    n = min(sum(map(bool, pattern(b,c,k)[:-2])) for k in F)
    extra = 3 if a and c else 0
    r = 2*n + extra
    g = 11 if a and c else 8 if b or c else 0
    # A alone also has the general nonplane support bound of RR11.
    lower = max(15, r+g)
    print(f'{a}{b}{c}  {r:8d}  {g:4d}  {lower:5d}')
