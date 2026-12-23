"""Test the 13.13 single-digit lift. Reuse the field and functions of 13.12."""
import json
import subprocess
import sys
from pathlib import Path

if not __debug__ or len(sys.argv) != 3 or sys.argv[2] not in ("2", "3"):
    raise SystemExit("usage: python3 check.py /path/to/gp 2|3 (assertions required)")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "local"))
import local as L
L.configure(int(sys.argv[2]))
from local import P, R, s, i, act, add, tr, cut

N = L.N // 3
e = L.e


def projection(h):
    """First combine the two coordinates of the kernel of ell."""
    t = tr(s)
    dr = -add(add(s, s), tr(t))
    delta = add(dr, i * dr)
    tau = add(add(add(s, tr(t)), tr(tr(t))), i * t)
    g = cut(-add(s, s))
    # Check the kernel generators and unique cyclic coordinate.
    autos = set()
    for k in range(8):
        for l in range(3 * N):
            z = R(-11, -11)**k * R(37, 3)**l
            for j in range(3 * N):
                a, b = (z * pow(-2, j, L.mod)).coeff(0)
                assert (a*a + b*b - (-1)**k * pow(4, j, L.mod)) % L.mod == 0
                autos.add((a, b))
    assert len(autos) == e

    # Track Re and Im exponents modulo 3N to retain the coarse root modulo cubes.
    v = w = R(1)
    for k in range(8):
        a, b = (R(-11, -11)**(-k)).coeff(0)
        v, w = cut(v*h**(a % (3 * N))), cut(w*h**(b % (3 * N)))
        if k < 7:
            h = act(delta, h)
    for level in range(L.n):
        a, b = (R(37, 3)**(-3**level)).coeff(0)
        x, y = v, w
        for _ in range(2):
            x, y = act(tau, x), act(tau, y)
            x, y = (cut(x**(a % (3 * N))*y**(-b % (3 * N))),
                    cut(x**(b % (3 * N))*y**(a % (3 * N))))
            v, w = cut(v*x), cut(w*y)
        if level + 1 < L.n:
            tau = act(tau, act(tau, tau))

    v = cut(v * R(v.a, -v.b))
    assert not v.b
    coarse = lift = P([1])
    for j in range(3 * N):
        a = (-(j % N)*pow(-2, -j, 3 * N)) % (3 * N)
        coarse = coarse * v.a.pow_mod(a, L.f) % L.f
        lift = lift * v.a.pow_mod((-(j // N)) % 3, L.f) % L.f
        if j + 1 < 3 * N:
            v = act(g, v)
    return coarse, lift


def strip(z, k, *, root=False):
    """Remove 3^k-th powers, retaining the inverse root through cube precision."""
    assert int(z[0]) % 3 == 1
    inv = P([1])
    j, a = L.leading(z - 1)
    max_m = 3*e//2 if root else e//2
    for m in range(1, max_m + 1):
        if j > k*e + max_m:
            break
        t, sign = m, 1
        for _ in range(k):
            if 2*t == e:
                sign = -sign
            t = min(3*t, e+t)
        if t < j:
            continue
        if t > j:
            break
        b = P([1] + [0]*(m-1) + [-a*sign])
        if root:
            inv = inv * b % L.f
        z = z * b.pow_mod(3**k, L.f) % L.f
        j, a = L.leading(z-1)
    return inv, j


def run():
    F, psi = map(json.loads, subprocess.check_output(
        [sys.argv[1], "-fq", Path(L.__file__).with_name("torsion.gp")]
    ).splitlines())
    L.f = L.field()
    coarse, lift = projection(L.series(F, psi))
    m = cut(L.miller()).a
    j = {3: 1, 9: 5}[N]
    w, depth = strip(coarse * m.pow_mod(3 * N - j, L.f) % L.f, L.n-1, root=True)
    bound = (2*L.n+1)*e//2
    print("N", N, "j", j, "root depth", depth, "required >", bound)
    assert depth > bound
    for carry in [P([1]), lift]:
        z = w*w*carry % L.f
        depths = [strip(z*m.pow_mod(d, L.f) % L.f, 1)[1] for d in range(3)]
        ok = [d for d, v in enumerate(depths) if v > 3*e//2]
        print("omit" if carry is not lift else "include", "R, cube depths", depths,
              "required >", 3*e//2, "digits", ok)
        if carry is not lift:
            assert not ok
    assert len(ok) == 1
    new = (-j + N * ok[0]) % (3 * N)
    print("new exponent", new)
    assert new == {3: 5, 9: 13}[N]


if __name__ == "__main__":
    run()
