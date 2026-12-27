"""Recheck record ties and improvements at length 17 without pair updates."""
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from pathlib import Path
from runpy import run_path
import sys
from check import load, root

if not __debug__:
    raise RuntimeError("Enable assertions")
api = run_path(str(root/"nine/check.py"))
mul, power = api["mul"], api["power"]
D = 2187
m = 3*D
n = m+487
d = 1134*D
prior = Fraction(122,5103)


def verify(row):
    w,s,j,h,c = row
    s,j,h,c = map(int,(s,j,h,c))
    _,(a,b) = next(load(sys.argv[1],{w:5*m+486}))
    assert not any(a[:2*m]) and not any(b[:4*m]) and b[4*m]==s
    g = [s*x%3 for x in a[2*m:2*m+n]]
    e = [(s*x-y)%3 for x,y in zip(b[4*m:],power(g,2))]
    assert not any(e[:2*m//3])
    H = [(x+y)%3 for x,y in zip(power(g,7),mul(power(g,5),e))]
    for i in range(0,n,3):
        H[i] = (H[i]+e[(2*m+i)//3])%3
    assert not any(H[:m+j]) and H[m+j] == h and -g[0]*h%3 == c
    J = 27*D+j
    ratio = Fraction(J,d)
    assert ratio >= prior
    return (w,J,c,ratio,"match" if ratio==prior else "improve")


lines = Path(__file__).with_name("expected.txt").read_text().splitlines()
rows = [r for r in map(str.split,lines[2:-1]) if int(r[2])>=243]
assert len(rows)==18
with ThreadPoolExecutor(max_workers=3) as pool:
    for result in pool.map(verify,rows):
        print(*result,flush=True)
