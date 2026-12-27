"""Run with the compiled fast_suffix executable. No stored response rows."""
from pathlib import Path
from runpy import run_path

api = run_path(str(Path(__file__).resolve().parents[1]/"entrance/check.py"))
read, power, first = (api[name] for name in ("read", "power", "first"))


def unit(a, d, n):
    assert len(a) >= d+n+1
    return [v*a[d] % 3 for v in a[d:d+n+1]]


def mul(a, b):
    assert len(a) == len(b)
    return [sum(a[j]*b[i-j] for j in range(i+1)) % 3 for i in range(len(a))]


def test(v, k, family):
    u = v[:-1]
    h = 5*k
    jobs = {u: 24*k+h, v: 39*k+h, v+"00": 36*k+h}
    for c in "12":
        jobs[v+"00"+c+c] = 216*k+h
    data = read(jobs)
    a, b = data[u]
    d, alpha = first(a)
    assert (d, first(b)) == (12*k, (24*k, 1 if v[-1] == '1' else -1))
    m, gamma = first(data[v][0])
    assert m == 39*k and first(data[v+"00"][0]) == (36*k, alpha)
    delta = alpha*gamma
    z = unit(a, d, h)
    y = unit(data[v][0], m, h)
    x = unit(data[v+"00"][0], 36*k, h)
    assert x == [(a+b) % 3 for a, b in zip(power(z, 3), [0]*(3*k)+[delta*t for t in y])]
    f = [(a-b) % 3 for a, b in zip(power(x, 9), mul(z, power(y, 8)))]
    g = power(y, 25)
    comparison = [((f[i//3] if i % 3 == 0 else 0) -
                   (delta*g[i-3*k] if i >= 3*k else 0)) % 3 for i in range(h+1)]
    j, coeff = first(comparison)
    if family:
        assert (j, coeff) == (13*k//3, -1)
    if k % 3:
        assert j <= 4*k
    for c in (1, -1):
        A, B = data[v+"00"+str(c % 3)*2]
        assert first(A) == (189*k, gamma) and first(B) == (216*k, -c)
        U = unit(A, 189*k, h)
        V = unit(B, 216*k, h)
        assert U == mul(power(x, 2), power(y, 3)) and V == power(x, 6)
        p, q = power(U, 8), power(V, 7)
        assert first([(r-l) % 3 for l, r in zip(p, q)]) == (j, coeff)
        assert first([(r+l) % 3 for l, r in zip(p, q)]) == (0, -1)
    print(v, k, alpha, gamma, delta, f[k], f[4*k//3] if k % 3 == 0 else "-",
          g[k], comparison[4*k], j, coeff, 221*k)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("v k alpha_u alpha_v delta F_k F_4k/3 G_k D_4k J lc final_cap")
    for v in ["10122011", "10211022", "20122011", "20211022"]:
        test(v, 2, False)
    for v in ["1011111011", "1011122022"]:
        test(v, 6, False)
    for prefix, D in [("0", 1), ("100", 2), ("120", 4), ("110", 5), ("1100", 5), ("1220", 6)]:
        test(prefix+"1210122011", 6*D, False)
    for n in range(5):
        test("10"*n+"1210122011", 6*2**n, True)
