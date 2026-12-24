"""Second and fourth log moments via the independent level-96 lift."""
from functools import lru_cache
from pathlib import Path
import sys

base = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(base / "signed/atlas"))
sys.path.insert(0, str(base / "cyclotomic"))
from audit import kernel
from independent.lift import moments, pieces

n = 20
m = 3**13
width = 104
mask = (1 << width)-1
assert (n+1)**3 * m**4 <= mask
scales = []
for i in range(1, 15):
    p = 1
    while i % (3*p) == 0:
        p *= 3
    scales.append((p, (-1)**(i+1)*pow(i//p, -1, m)))


@lru_cache(maxsize=65536)
def series(r):
    assert r % 3 == 0
    return tuple((pow(r, i, m*p)//p)*q % m for i, (p,q) in enumerate(scales, 1))


@lru_cache(maxsize=65536)
def logarithm(v):
    return sum(series(((v if v % 3 == 1 else -v)-1) % m)) % m


def calc(twist, data):
    states, index, x, y = data
    D, weights = kernel(twist)
    den = pow(D, -1, m)
    eps = dict(weights)[3]
    X, Y = [0,0], [0,0]
    for u, chi in weights:
        for j in range(3):
            if (u*den+j) % 3 == 0:
                continue
            for sign, key, (a,b,c,d) in pieces((u,1,D,0), j, states):
                inv = pow(a, -1, m)
                v = (u*den+b*inv) % m
                r = (d*D+u*c)*pow(b*D+u*a, -1, m) % m
                t = c*inv % m
                # Nonnegative packed coefficients preclude carries in either power.
                z = logarithm(v)
                for i, (l,h) in enumerate(zip(series(r), series(t)), 1):
                    z += ((l-h) % m) << (width*i)
                square = z*z
                off = index[key]
                for j2, value in enumerate((square, square*square)):
                    a0 = b0 = 0
                    for k in range(off, off+n+1):
                        w = value & mask
                        a0 += w*y[k]
                        b0 += w*x[k]
                        value >>= width
                    X[j2] -= sign*chi*a0
                    Y[j2] -= sign*chi*eps*b0
    ell = logarithm(4)//3
    out = []
    for j, degree in enumerate((2,4)):
        power = 3**degree
        assert X[j] % power == Y[j] % (3*power) == 0
        factor = pow((4 if D==twist else 8)*(2 if degree==2 else 8)*ell**degree,-1,2187)
        out.append([X[j]//power*factor % 2187, Y[j]//(3*power)*factor % 2187])
    (a,b), (x,y) = out
    raw = (x*b-y*a+a*b*pow(10,-1,2187)) % 2187
    assert raw % 3 == 0
    return [twist, *out, raw//3]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    data = moments(n)
    from heights import read
    twists = [386,731,323] + [r[0] for r, _ in read(Path(__file__).with_name("replay.txt"))]
    for d in (map(int, sys.argv[1:]) if sys.argv[1:] else twists):
        print(calc(d, data), flush=True)
