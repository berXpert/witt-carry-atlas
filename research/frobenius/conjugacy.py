"""Two centered word families in F9. The input driver computes integer ghosts only."""
from argparse import ArgumentParser
from fractions import Fraction
from hashlib import sha256
from math import comb
from pathlib import Path

from nonlinear_audit import add, scale, shift
from signed_audit import below, read, run
from unit_free import multiply, digits


# A series is a pair (real, imaginary) with sparse integer grid indices.
def cut(z, end):
    return tuple(below(x, end) for x in z)


def plus(*zs):
    return tuple(add(*xs) for xs in zip(*zs))


def minus(z, w):
    return plus(z, tuple(scale(x, -1) for x in w))


def times_i(z):
    return scale(z[1], -1), z[0]


def frob(z, n, end):
    return cut((shift(z[0], 3**n), scale(shift(z[1], 3**n), (-1)**n)), end)


def S(z, end, sign=-1):
    return plus(cut(z, end), tuple(scale(p, sign) for p in frob(z, 1, end)),
                frob(z, 2, end))


def power(z, exponent, grid, end, sign=-1):
    """Apply (1 - sign*F)^(2*exponent), using generalized binomials."""
    out = ({}, {})
    r = 0
    c = 1
    while grid*3**r < end:
        if c % 3:
            out = plus(out, tuple(scale(p, (-sign)**r*c) for p in frob(z, r, end)))
        c = c*(2*exponent-r)//(r+1)
        r += 1
    return out


def mask(j, grid):
    coeff = {0: 1}
    for r, d in enumerate(digits(j+1)):
        for _ in range(d):
            coeff = add(coeff, scale(shift(coeff, offset=3**r), -1))
    end = grid*3*9**j//2
    assert all(end % 3**r == 0 for r in coeff)
    return {end-end//3**r: -c % 3 for r, c in coeff.items() if r}


def evolve(z, j, grid):
    d = grid*9**j
    end = 3*d//2
    p, q = z
    return plus(S(z, end), (shift(multiply(end-d, p, p), offset=d),
                            multiply(end, mask(j, grid), q)))


def read_pair(j, grid, last, driver, cache):
    l = 3**j
    out = []
    for kind, word, baseline, unit in (
        ('P', '1'*(6*j+4)+'2', 81*l**3, 9*l),
        ('Q', '20'+'1'*(6*j+2)+'2', 30*l**3, 4*l)):
        assert grid % unit == 0
        cap = baseline+unit*3*9**(last-1)//2
        raw = run(driver, word, cap) if cache is None else (cache / (kind+str(j))).read_bytes()
        assert len(raw) >= 4*(cap//2+1)
        rows = read(raw[:4*(cap//2+1)], cap)
        f = {(2*r-baseline)*(grid//unit): row[2]-48
             for r, row in enumerate(rows) if row[2] != 48}
        assert min(f) == grid
        out.append(f)
    p, q = out
    assert below(p, 2*grid+1) == {grid: 1, 5*grid//3: 1}
    assert below(q, 2*grid+1) == {grid: 2, 2*grid: 2}
    return p, q


def ray_map(f, seed, grid, end, inverse=False):
    """Replace t^(3^r) by seed^(3^r) over F3. Solve in increasing degree."""
    assert min(seed) == grid
    out = below(f, end)
    k = 1
    while k*grid < end:
        d = k*grid
        c = (out if inverse else f).get(d, 0)
        if c:
            if inverse:
                a = c*seed[grid] % 3
                out = add(out, scale(below(shift(seed, k), end), -a), {d: a})
            else:
                out = add(out, {d: -c}, scale(below(shift(seed, k), end), c))
        k *= 3
    return out


def transport(f, a, b, grid, end):
    def parity(x):
        sign = 1
        while x % 3 == 0:
            x //= 3
            sign = -sign
        return sign
    h = ray_map(f, a, grid, end, inverse=True)
    twisted = {r: c*parity(r)*parity(grid) % 3 for r, c in h.items()}
    return ray_map(twisted, b, grid, end)


def first(p, grid):
    r = min(p)
    return str(Fraction(r, grid)), p[r]


def decode(f, seed, grid, end, sign):
    """Work from one finite shadow, with only the corresponding limiting seed."""
    g = ray_map(f, seed, grid, end, inverse=True)
    ray = []
    t = grid
    while t < end:
        ray.append(t)
        t *= 3
    off = min(set(g)-set(ray))
    coeffs = [g.get(t, 0)*sign**i % 3 for i, t in enumerate(ray) if t < off]
    top = len(coeffs)-1
    assert top > 0 and top % 2 == 0
    assert coeffs == [comb(top, i) % 3 for i in range(top+1)]
    index = 0
    place = 1
    while place <= top:
        index += coeffs[place]*place
        place *= 3
    assert index == top
    return index//2, off


def recover_mask(q, defect, j, grid, stop):
    """Divide the measured defect by Q without Pascal data."""
    assert min(q) == grid
    remainder = defect.copy()
    result = {}
    while remainder:
        pos = min(remainder)
        t = pos-grid
        assert t >= grid*9**j
        c = remainder[pos]*q[grid] % 3
        result[t] = c
        remainder = add(remainder, scale(shift(below(q, stop-t), offset=t), -c))
    assert result == mask(j, grid)
    return result


def root_operator(coeff, j, stop):
    # G_j = F^(j+1) L_j. Use a formal F index as the dictionary key.
    g = {j+1: 1}
    for t, c in coeff.items():
        r, distance = 0, stop-t
        assert distance > 0
        while distance < stop:
            distance *= 3
            r += 1
        assert distance == stop and 1 <= r <= j+1
        g[j+1-r] = -c % 3
    return g


def apply_operator(g, f, end):
    return add(*(scale(below(shift(f, 3**r), end), c) for r, c in g.items()))


def check_square(g, j):
    square = add(*(scale(shift(g, offset=r), c) for r, c in g.items()))
    assert square == {r: (-1)**r*comb(2*j+2, r) % 3
                      for r in range(2*j+3) if comb(2*j+2, r) % 3}


def check(driver, last, cache):
    grid = 36*3**last
    end = grid*3*9**(last-1)//2
    seq = {j: read_pair(j, grid, last, driver, cache) for j in range(1, last+1)}
    omega = power(seq[last], -last, grid, end)
    a, b = omega
    assert power(omega, last, grid, end) == cut(seq[last], end)
    print(f'Grid 1/{grid}, limiting seed below {Fraction(end,grid)}: {len(a)} real, {len(b)} imaginary terms')
    for j in range(1, last):
        z, actual = seq[j], seq[j+1]
        d = 9**j
        stop = grid*3*d//2
        assert evolve(z, j, grid) == cut(actual, stop)
        dp, dq = minus(cut(actual, stop), S(z, stop))
        n = 1
        while (j+1) % (3*n) == 0:
            n *= 3
        h = stop-stop//3**n+grid
        assert min(dp) == grid*(d+2) and dp[min(dp)] == 1
        assert min(dq) == h and dq[h] == (-(j+1)//n) % 3
        lp, lq = power(omega, j, grid, end)
        p, q = z
        assert first(add(p, scale(lp, -1)), grid) == (str(d+2), 2)
        assert first(add(q, scale(lq, -1)), grid) == (str(h//grid), -dq[h] % 3)
        assert transport(lp, a, b, grid, end) == lq
        assert transport(lq, b, a, grid, end) == lp
        assert decode(p, a, grid, end, 1) == (j, min(dp))
        assert decode(q, b, grid, end, -1) == (j, min(dq))
        measured = recover_mask(q, dq, j, grid, stop)
        g = root_operator(measured, j, stop)
        check_square(g, j)
        twisted = {r: c*(-1)**r % 3 for r, c in g.items()}
        for op, seed, target in ((twisted, a, actual[0]), (g, b, actual[1])):
            assert apply_operator(op, apply_operator(op, seed, stop), stop) == below(target, stop)
        print(f'  From Q defect alone: G_{j}(F) by index {dict(sorted(g.items()))}, both squared actions passed on calibrated seeds')
        cross_error = add(transport(p, a, b, grid, end), scale(q, -1))
        assert min(cross_error) == min(min(dp), min(dq))
        print(f'  Each shadow decoded j={j}, finite transfer first error {Fraction(min(cross_error), grid)}')
        print(f'{j}->{j+1}: below {Fraction(stop, grid)}, first defects {first(dp,grid)} and {first(dq,grid)}, corrected mismatches 0')
        print(f'  Lattice positions {stop} (including absent powers), phase and inverse checks passed')
    # 27 values of the parameter. Some agree to the finite cutoff.
    for phase in range(27):
        z = power(omega, phase, grid, end)
        assert S(times_i(z), end, 1) == times_i(S(z, end))
        assert transport(z[0], a, b, grid, end) == z[1]
        assert transport(z[1], b, a, grid, end) == z[0]
    print('27 generated phases checked both ways, scalar conjugacy passed')
    for j in range(1, 41):
        g = 36*3**(j+1)
        r = 3*g*9**j//2
        coeff = mask(j, g)
        check_square(root_operator(coeff, j, r), j)
        via = add(shift(coeff, 9), {6*r: 1}, scale(shift(coeff, 3, 6*r), -1))
        assert via == mask(j+1, g)
        assert coeff == {r-r//3**n: (-1)**(n+1)*comb(j+1, n) % 3
                         for n in range(1, j+2) if comb(j+1, n) % 3}
    print('40 digit-mask recurrences and operator squares checked')
    for m in range(1, 7):
        j = 3**m-2
        grid = 2
        stop = 3*9**j
        g = root_operator(mask(j, grid), j, stop)
        assert g == dict.fromkeys(range(j+2), 1)
        # Negative powers of T indexed by r stand for T^(-1/3^r).
        h = {j+1-t: c for t, c in g.items() if t != j+1}
        y = {r: (-1)**(r+1)*c % 3 for r, c in h.items()}
        def cube(f):
            return {r-1: c for r, c in f.items()}
        assert add(cube(h), scale(h, -1)) == {0: 1, j+1: 2}
        assert add(cube(y), y) == {0: 1, j+1: 2}
    print('6 special indices through j=727 checked algebraically, including both signed tails')
    for j in range(1, 33):
        # Repeated substitution of the forced nonzero terms below relative degree 1.
        g = 3**j
        u = {g-g//3**r: (-1)**(r-1) % 3 for r in range(1, j+1)}
        # u + X^(2/3) u^(1/3) = X^(2/3), with one uncancelled tail.
        check_tail = add(shift(u, 3), shift(u, offset=2*g), {2*g: 2})
        assert check_tail == {3*g-1: (-1)**(j-1) % 3}
    print('32 substitution truncations checked')


def forecast(driver, cache):
    """A prediction for j=4, using only j=3 as input."""
    grid = 36*3**4
    end = grid*2187//2
    z = read_pair(3, grid, 4, driver, cache)
    pred = evolve(z, 3, grid)
    plain = S(z, end)
    print('Forecast k=11 -> 14, strict cutoff 2187/2. No k=14 input.')
    for name, unit, baseline, a, b, err, expected in zip(
            'PQ', (729, 324), (81**4, 30*81**3), pred, plain,
            minus(pred, plain), (731, 730)):
        stride = grid//unit
        assert all(t % stride == 0 and (baseline+t//stride) % 2 == 0 for t in a)
        assert min(err) == expected*grid and err[min(err)] == (1 if name == "P" else 2)
        stream = bytes(48+a.get(t, 0) for t in range(0, end, stride))
        pos = min(err)
        print(f'{name} baseline {baseline}, unit {unit}, {len(a)} nonzero of {len(stream)} shifts')
        print(f'  degree {baseline+pos//stride} (T^{expected}): plain {b.get(pos, 0)}, corrected {a.get(pos, 0)}')
        print(f'  SHA-256 {sha256(stream).hexdigest()}')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    ap = ArgumentParser(description=__doc__)
    ap.add_argument('driver')
    ap.add_argument('--last', type=int, choices=[2, 3], default=3)
    ap.add_argument('--cache', type=Path, help='Directory of raw P1, Q1, ... centered rows')
    ap.add_argument('--forecast', action='store_true', help='Predict k=14 from longer k=11 inputs')
    args = ap.parse_args()
    if args.forecast:
        forecast(args.driver, args.cache)
    else:
        check(args.driver, args.last, args.cache)
