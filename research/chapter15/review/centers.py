"""Replay the two centers via the existing G4 ghost engine."""
import subprocess
import sys
from pathlib import Path


def read(word, a, cap):
    data = subprocess.check_output([sys.argv[1], word, str(a), str(cap)]).rstrip(b"\n")
    assert len(data) == cap+1 and not data.strip(b"012")
    return [x-48 for x in data]


def test(word, a, cap):
    f = read(word, a, cap)
    d = next(i for i, x in enumerate(f) if x)
    # B = -A' - (s^3-s)A'' is Q^3. Check every coefficient through cap-1.
    b = [i*(i-2)*f[i] % 3 for i in range(1, len(f))]
    for i in range(2, cap-1):
        b[i+1] = (b[i+1] - i*(i-1)*f[i]) % 3
    assert not any(b[1::3]) and not any(b[2::3])
    e = next(i for i, x in enumerate(b) if x)
    return d, f[d], e//3, b[e], f[e-1], f[e+1]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    archive = Path(sys.argv[2]).read_text().splitlines() if len(sys.argv) > 2 else None
    if archive is not None:
        assert len(archive) == 45
    for k in range(1, 11):
        cap = 8*3**k
        seen = {}
        for h in range(1, k+1):
            word = "1"*(2*h)+"2"+"1"*(2*(k-h))+"2"
            u, v = (test(word, a, cap) for a in range(2))
            print(k, h, *u, *v, flush=True)
            if archive is not None and k <= 9:
                row = archive[k*(k-1)//2+h-1].split()
                fields = (0, 1, 4, 5, 7, 11, 9, 10, 12, 13, 15, 19, 17, 18)
                assert tuple(int(row[i]) for i in fields) == (k, h, *u, *v)
            if h < k and k%3 != 2:
                assert u[0] == v[0] == 4*3**k and u[2] < v[2]
                assert 3*u[2] <= 47*3**(k-2)+4 < 6*3**k-3**h-2 <= 3*v[2]
                key = u[2], v[2]
                assert key not in seen, (k, seen.get(key), h, key)
                seen[key] = h
