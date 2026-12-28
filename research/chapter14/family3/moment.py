"""One doubled binomial moment per sign, with an explicit tail budget."""
from collections import Counter
from json import loads
from math import comb, isqrt, prod
from pathlib import Path
from flint import arb, ctx

if not __debug__:
    raise RuntimeError("Enable assertions")
ctx.prec = 192


def kernel(M, n, target):
    m = 3**n
    Q = 3*m
    b = (m-2+(-1)**n)//4
    i = b+target
    assert i < m-1
    w = [(comb(j, i)+1) % 3 - 1 for j in range(m)]
    w[0] -= sum(w)
    assert sum(w) == 0
    terms = Counter()
    for j, v in enumerate(w):
        t = pow(4, j, Q)
        for a in (t, -pow(t*M, -1, Q)):
            terms[a % Q] += v

    def collapsed(r):
        counts = Counter()
        for a, v in terms.items():
            x = a*r % Q
            counts[min(x, Q-x)] += v
        return {x:v for x,v in counts.items() if v}

    # v_3(k)=1 forces a_k=0. For 9 | k check cosine cancellation
    # exactly, retaining the class if this test is inconclusive.
    return i, sum(map(abs, w)), {r:collapsed(r) for r in range(1, Q+1)
                                if (r % 3 or r % 9 == 0) and collapsed(r)}


def control(M, n, J, W, row, A, B, target):
    Q = 3**(n+1)
    i, norm, weights = kernel(M, n, target)
    assert len(row) == Q and A > 0 and B < 0
    P = 2**80
    d = arb(A*A-4*B).sqrt()
    omega = arb.pi()/d.sqrt().agm(((d-A)/2).sqrt())
    eta = 2*arb.pi()/arb(M).sqrt()
    assert W < P*(-eta).exp() < W+1
    z = (-eta/Q).exp()
    cos = [(2*arb.pi()*x/Q).cos() for x in range(Q)]
    moment = sum(row[r-1]*z**r*sum(v*cos[x] for x,v in counts.items())
                 for r,counts in weights.items()) * 2 / (P*omega)
    radius = (2*(-eta*J).exp()/(1-z) + arb(Q*J*(2*J+2))/P)*4*norm/omega
    assert radius < arb("0.02")
    integer = (moment + arb(0, radius)).unique_fmpz()
    assert integer is not None
    print("M layer raw-index doubled-moment trit", M, n, i, integer, integer % 3)
    return int(integer % 3)


def budget(M, n):
    Q = 3**(n+1)
    i, norm, weights = kernel(M, n, 4)
    assert set(weights) == {r for r in range(1,Q+1) if r % 3}
    J = isqrt(25*M)+1
    K = Q*J
    eta = 2*arb.pi()/arb(M).sqrt()
    decay = (-eta*J).exp()
    block = 2*(1+arb(2*K).sqrt().log())/(arb(K).sqrt()*(1-(-eta/Q).exp())) + 2*arb(2).sqrt()
    tail = block*decay/(1-decay)
    P = 2**128
    assert ((-eta).exp()*P).floor().unique_fmpz() is not None
    updates = J*len(weights)
    rounding = arb(updates*(2*J+2))/P
    assert (tail+rounding)*4*norm/arb("0.00108805") < arb("0.02")
    print("layer raw-index norm J updates", n, i, norm, J, updates)
    return updates


data = Path(__file__).resolve().parents[2] / "signed/excessone/data.jsonl"
records = [loads(line) for line in data.read_text().splitlines()]
models = {v[3]:v[4:6] for v in records[:2]}
targets = {602329208:4, 232530200:6}
assert [(v[0],v[1]) for v in records[2:]] == [
    (602329208,2), (602329208,3), (232530200,3), (232530200,4)]
assert [control(*v, *models[v[0]], targets[v[0]]) for v in records[2:]] == [1,1,2,0]

M = 442007406363909630128846
factors = (2,88499,266711,2700449)
N = prod(factors)*266711
assert 13*N == M
print("lower level and edges", N, prod(p+1 for p in factors)*266711)
total = sum(budget(M,n) for n in (2,3))
print("total", total)
assert total == 239341095227664

# Recover the lowered prefix up to a unit from the archived upper rows.
# This checks the triangular division, not existence of the eigenline.
rows = data.with_name("replay.txt").read_text().splitlines()
for index, (level,n,_,_,_) in enumerate(records[2:]):
    m = 3**n
    b = (m-2+(-1)**n)//4
    H = targets[level]-3
    ell = 13 if H == 1 else 37
    exponent = next(j for j in range(m) if ell*pow(4,j,3*m) % (3*m) in (1,3*m-1))
    factor = [(int(k == 0)-comb(exponent,k)) % 3 for k in range(m)]
    assert next(k for k,v in enumerate(factor) if v) == H
    row = list(map(int, rows[2*index+1].split()[4:]))
    assert len(row) == m
    rest = [sum(v*comb(j,k) for j,v in enumerate(row)) % 3 for k in range(m-1)]
    lower = []
    for j in range(m-1-H):
        c = rest[j+H]*factor[H] % 3  # both units are self-inverse
        lower.append(c)
        for k in range(H,m-1-j):
            rest[j+k] = (rest[j+k]-c*factor[k]) % 3
    assert not any(rest) and not any(lower[:b+3])
    assert next(k for k,v in enumerate(lower) if v)-b == [3,3,3,7][index]
    print("lowered prefix layer raw-index trit", n, b+3, lower[b+3])
