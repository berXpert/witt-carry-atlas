"""Independent plus quotient by exact finite sums and denominators only."""
from fractions import Fraction as Q
from math import comb, gcd, isqrt
from pathlib import Path
from subprocess import check_call, check_output
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent


def edges():
    # Manin table from T_5 on level 32. Solve modulo 101, then
    # verify the symmetric lift against every integer equation.
    reps = [(1, j) for j in range(32)] + [(j, 1) for j in range(0, 32, 2)]

    def idx(a, b):
        return (b*pow(a, -1, 32) % 32 if a % 2 else
                32 + (a*pow(b, -1, 32) % 32)//2)

    def path(a, b):
        if b == 0:
            return
        d = gcd(a, b)
        a, b = a//d, b//d
        while b > 1:
            # Shortest denominator Farey neighbour with a*l-b*k=+-1.
            v = pow(a, -1, b)
            s = 1
            if v*2 > b:
                v, s = b-v, -1
            yield idx(b, v)
            a, b = (a*v-s)//b, v
        yield idx(1, 0)

    def hecke(a, b):
        yield from path(5*a, b)
        for u in range(5):
            yield from path(a+u*b, 5*b)

    equations = []

    def add(pos, neg=(), val=0):
        row = [0]*48+[val]
        for i in pos:
            row[i] += 1
        for i in neg:
            row[i] -= 1
        equations.append(row)

    add([idx(1, 0)], val=1)
    for c, d in reps:
        i = idx(c, d)
        add([i], [idx(c, -d)])
        add([i, idx(d, -c)])
        add([i, idx(d, -c-d), idx(-c-d, c)])
        start, end = ((-1, d), (0, 1)) if c == 1 else ((0, 1), (1, c))
        add([i, i, *hecke(*end)], hecke(*start))

    work = equations.copy()
    for i in range(48):
        piv = next(j for j in range(i, len(work)) if work[j][i] % 101)
        work[i], work[piv] = work[piv], work[i]
        inv = pow(work[i][i], -1, 101)
        work[i] = [x*inv % 101 for x in work[i]]
        for j, r in enumerate(work):
            if j != i and r[i]:
                work[j] = [(a-r[i]*b) % 101 for a, b in zip(r, work[i])]
    ans = [(r[-1]+50) % 101-50 for r in work[:48]]
    assert all(sum(x*y for x, y in zip(eq, ans)) == eq[-1] for eq in equations)
    return [ans[idx(i, j)] if i % 2 or j % 2 else 0
            for i in range(32) for j in range(32)]


def analytic():
    with TemporaryDirectory() as tmp:
        file = Path(tmp) / 'moments'
        check_call(['c++', '-O3', '-std=c++17', str(HERE/'moments.cpp'), '-o', str(file)])
        data = check_output([str(file)], input=' '.join(map(str, edges())), text=True)
    old = [0, 0]
    rows = data.splitlines()
    assert len(rows) == 13
    print("n conductor first second_mod_3^n sign residue")
    for index, row in enumerate(rows, 1):
        n, b, first, second = map(int, row.split())
        k = n//2
        assert n == index and b == 3**(n+1) and first % 3**n == 0
        A, rem = divmod((-1)**(k+1)*second, 3**k)
        m = (n+1)//2
        A %= 3**m
        assert rem == 0 and A % 3**(m-1) == old[n%2]
        old[n%2] = A
        print(n, b, first, second % 3**n, '+' if n%2 else '-', A)
    return old[1], old[0]


def ratio(q, m):
    return q.numerator*pow(q.denominator, -1, m) % m


def unit_log(a, modulus):
    # log(a) = log(a^2)/2. Summation through j=30.
    t = (a*a-1) % modulus
    assert t % 3 == 0
    return ratio(-sum(Q((-t)**j, 2*j) for j in range(1, 31)), modulus)


def heights(x):
    A = -1156

    def triple(x):
        y2 = x**3+A*x
        return x-8*y2*(x**6+5*A*x**4-5*A**2*x**2-A**3)/(3*x**4+6*A*x*x-A*A)**2

    def denominator(x):
        e = isqrt(x.denominator)
        assert e**2 == x.denominator
        assert all(e % p == 0 or x.numerator % p for p in (2, 17))
        return e

    xx = (x*x-A)**2/(4*(x**3+A*x))
    for _ in range(3):
        xx = triple(xx)
    e, f = denominator(xx), denominator(triple(xx))
    assert e % 81 == 0 and f % 243 == 0
    mod = 3**14
    d = ratio(Q(f, 3*e), mod)
    H = unit_log(d, mod)
    assert H % 3**7 == 0
    m = 54
    return ratio(Q(H, 12*m*m), 3**7), ratio(1/(9*m*m*xx), 3**7)


def arithmetic():
    modulus = 3**7
    # Inputs are x(P), x(Q), x(P+Q).
    vals = [heights(x) for x in (Q(-2), Q(-16), Q(2178, 49))]
    h, z = zip(*vals)

    def det(v):
        a, b, c = v
        return (a*b - (c-a-b)**2*pow(4, -1, modulus)) % modulus

    assert det(z) == 0
    # Y = det(B/3), J = minus mixed coefficient for B/3 and log-square/9
    Y = det(h)
    J = (Y - det([a+b for a,b in vals])) % modulus
    u = (9**3-1)//4
    v = 3*u+1
    c = ratio(Q(comb(2*u, u), comb(2*v, v)*289**(v-u)), modulus)
    ell = unit_log(4, 3*modulus)//3
    assert ell % 3 == 1 and c % 3
    R = (2*Y + 6*J*pow(c, -1, modulus))*pow(ell, -2, modulus) % modulus
    print("B/3", *h)
    print("log^2/9", *z)
    S = (2*Y - 2*J*pow(c, -1, modulus))*pow(ell, -2, modulus) % modulus
    print("Y J c ell/3 R+ R-", Y, J, c, ell, R, S)
    return R, S


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    R, S = arithmetic()
    A, B = analytic()
    m = 3**7
    q = A*pow(R, -1, m) % m
    print("A+ / R+ mod", m, q)
    assert (q, q*R % m) == (2, A)
    assert B == q*S % (3**6) and S % 9 in (3, 6)
    print("A- and uR- mod", 3**6, B, q*S % (3**6))
