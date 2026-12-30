"""Check the sole extra seed, plus optional independent differentiated jets."""
import argparse
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from derivative.check import ghost, upstream


def row(w, p, cap, driver):
    if driver is None:
        u = bytes(ghost(w, cap))
    else:
        raw = subprocess.check_output([driver, w, '1', str(cap)])
        assert raw[-1:] == b'\n' and not raw[:-1].strip(b'012')
        u = raw[:-1].translate(bytes(i%3 for i in range(256)))
    assert len(u) == cap+1 and not any(u[1::2])
    assert p%6 == 4 and u[p] and not any(u[1:p:3]) and not any(u[2:p:3])
    return u


def parts(u, p):
    return u[p::6], u[p+4::6]


def contact(a, b):
    # J(Da,Db) from cross products of their two noncube sections.
    p, q = a
    u, v = b
    n = min(map(len, (p, q, u, v)))
    assert 4*n < 2**24

    def pack(x):
        digits = bytearray(3*n)
        digits[::3] = x[:n]
        return int.from_bytes(digits, 'little')

    lhs = (pack(q)*pack(u)).to_bytes(6*n, 'little')
    rhs = (pack(p)*pack(v)).to_bytes(6*n, 'little')
    for i in range(n):
        j = 3*i
        t = (sum(lhs[j:j+3])-sum(rhs[j:j+3]))*p[0]*u[0] % 3
        if t:
            return (6*i+4)*(1 if t == 1 else -1)
    return None


def seed(driver):
    w = '1'*8
    u = row(w, 262, 326, driver)
    v = row(w+'1', 424, 488, driver)
    n = row(w+'11', 748, 812, driver)
    assert not any(u[1:162]) and not any(v[1:414]) and not any(n[1:486])
    assert n[486] == 2
    assert u[162] == v[414] == u[262] == v[424] == n[748] == 2
    a, b, c = parts(u, 262), parts(v, 424), parts(n, 748)
    assert contact(a, b) == contact(c, b) == 64
    assert contact(a, c) is None
    mode = 'integer' if driver is None else 'direct'
    print(mode, 'h=4: F and T start at +64, G zero through 64, caps 326 488 812')


def compare(h, driver):
    r, a, b = 3**h, upstream(h), upstream(h+1)
    m = a-4*r//3 if h%3 == 1 else 4*r-a+2
    y = a-2*r
    z = 4*r-a+2
    limit = max(y, m)
    w = '1'*(2*h)
    U = row(w, a, a+limit, driver)
    V = row(w+'1', a+2*r, a+2*r+limit, driver)
    N = row(w+'11', b, b+limit, driver)
    X = row(w+'21', a+2*r, a+2*r+limit, driver)
    alpha = (-1)**((h-1)//3)
    assert U[2*r] == 2 and U[a] == V[a+2*r] == alpha%3
    assert N[b] == (-1)**(h//3)%3 and X[a+2*r] == (-alpha)%3
    o = 5*r+3**((h+2)//3) if h%3 == 1 else 4*r
    assert not any(V[1:o]) and V[o] == (1 if h%3 == 2 else 2)
    u, v = parts(U, a), parts(V, a+2*r)
    n, x = parts(N, b), parts(X, a+2*r)
    measured = contact(u, v), contact(u, n), contact(n, v), contact(u, x), contact(x, n)
    sigma = (-1)**h
    F = (-sigma*z, sigma*z, -sigma*y)[h%3]
    G = sigma*(y if h%3 == 1 else z)
    T = -sigma*z if h%3 == 2 else sigma*z
    assert measured == (F, G, T, -alpha*y, sigma*m), (h, measured)
    print(h, a+limit, a+2*r+limit, b+limit, *measured, flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--driver', type=Path, help='also check h=5 to 11 with direct.cpp')
    args = parser.parse_args()
    seed(None)
    if args.driver:
        driver = args.driver.resolve()
        seed(driver)
        print('h cap_A cap_W_X cap_next F G T J_U_X J_X_N')
        for j in range(5, 12):
            compare(j, driver)
