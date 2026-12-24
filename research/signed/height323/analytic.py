"""Independent E323 analytic quadratic via the level-96 moment lift."""
from pathlib import Path
import sys

base = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(base / "signed" / "atlas"))
sys.path.insert(0, str(base / "cyclotomic"))
from audit import kernel
from independent.lift import moments, pieces


def analytic():
    D, weights = kernel(323)
    assert D == 1292 and dict(weights)[3] == -1
    n = 36
    states, index, x, y = moments(n)
    m = 3**n
    den = pow(D, -1, m)

    # Evaluate (-1)^(i+1) s^i / i at multiples of 3.
    scales = []
    for i in range(1, 2*n+1):
        p = 1
        while i % (3*p) == 0:
            p *= 3
        scales.append((p, (-1)**(i+1)*pow(i//p, -1, m)))

    def logarithm(v):
        delta = (v if v % 3 == 1 else -v)-1
        assert delta % 3 == 0
        return sum((pow(delta, i, m*p)//p)*q
                   for i, (p, q) in enumerate(scales, 1)) % m

    def series(r):
        assert r % 3 == 0
        return [(pow(r, i, m*p)//p)*q % m
                for i, (p, q) in enumerate(scales[:n], 1)]

    aout = bout = 0
    for u, chi in weights:
        for j in range(3):
            if (u*den+j) % 3 == 0:
                continue
            for sign, key, (a, b, c, d) in pieces((u, 1, D, 0), j, states):
                inv = pow(a, -1, m)
                v = (u*den+b*inv) % m
                r = (d*D+u*c)*pow(b*D+u*a, -1, m) % m
                t = c*inv % m
                log = [logarithm(v)] + [(s-h) % m for s, h in zip(series(r), series(t))]
                assert all(i % 3 == 0 for i in log)
                w = [sum(log[i]*log[k-i] for i in range(k+1))//9 % m
                     for k in range(n+1)]
                off = index[key]
                aout -= sign*chi*sum(w[i]*y[off+i] for i in range(n+1))
                bout += sign*chi*sum(w[i]*x[off+i] for i in range(n+1))
    scale = pow(16*(logarithm(4)//3)**2, -1, m)
    assert bout % 3 == 0
    return [aout*scale % 3**27, bout//3*scale % 3**27]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    print("signed coefficients mod 3^27 =", analytic())
