"""Finite algebra checks for 14.9.7. No Selmer dimension is computed numerically."""
from itertools import product
from pathlib import Path
import subprocess
import sys

vectors = set(product(range(3), repeat=2))
zero = {(0, 0)}
C = {(i, 0) for i in range(3)}


def plus(x, y):
    return tuple((u+v) % 3 for u, v in zip(x, y))


def minus(x, y):
    return tuple((u-v) % 3 for u, v in zip(x, y))


def local():
    # H^1 classes (Frobenius value mod (F-1)V, inertia value in V[F-d]).
    cases = set()
    for d, a in product((1, 2), range(3)):
        def F(x):
            return ((d*x[0] + a*x[1]) % 3, x[1])

        def cube(x):
            return F(F(F(x)))

        def norm(x):
            return plus(x, plus(F(x), F(F(x))))

        def H(op):
            relations = {minus(op(x), x) for x in vectors}
            fixed = {x for x in vectors if x == op(x)}
            tame = {x for x in vectors if op(x) == tuple((d*u) % 3 for u in x)}
            cob = lambda x: min(plus(x, v) for v in relations)
            U = {(cob(x), y) for x, y in product(vectors, zero)}
            W = {(cob(x), y) for x, y in product(C, C)}
            D = {(cob(x), y) for x, y in product(vectors, C)}
            assert C <= tame and len(tame) == len(fixed)
            assert len(U) == len(W) == len(fixed)
            assert len(D) == 3*len(U) and 3*len(U & W) == len(W)
            return D, W, cob, tame

        D, W, _, tame = H(F)
        D3, W3, cob3, _ = H(cube)
        for x, y in product(vectors, tame):
            image = (cob3(norm(x)), y)
            assert (image in D3) == (y in C)
            if y in C:
                assert image in W3
        cases.add((d, len(W), len(W3)))
    assert cases == {(1, 9, 9), (1, 3, 9), (2, 3, 3)}
    print("All six Frobenius lifts mod 3 checked, (det, #W, #W after cubic)", sorted(cases))


def blocks():
    for n in range(21):
        N = 3**n
        b = (N-2+(-1)**n)//4
        assert b == sum(2*3**(i-1) for i in range(1, n) if (n-i) % 2)
        if n:
            assert N//3 <= N-b-1
        for m in (n+1, n+2):
            M = 3**m
            q = M-(M-2+(-1)**m)//4
            assert M-N >= 2*(M-q)
        for k in range(20):
            h = 3**k
            assert (min(h, N) == min(h, 3*N)) == (N >= h)
    print("Block and first stable-step identities checked for n=0..20 and h=3^0..3^19")

    # Partitions enumerate every nilpotent type in this dimension range.
    def partitions(n, bound):
        if not n:
            yield ()
        for v in range(1, min(n, bound)+1):
            for tail in partitions(n-v, v):
                yield (v,) + tail

    count = 0
    for size in range(28):
        for blocks in partitions(size, size):
            for cap in (1, 3, 9, 27):
                assert sum(min(v, cap) for v in blocks) >= min(size, cap)
            count += 1
    print("Truncation checked on", count, "partitions of sizes 0..27")


def triples(gp):
    rows = []
    path = Path(__file__).resolve().parents[1] / "fixedrank" / "replay.txt"
    for line in path.read_text().splitlines():
        if line.startswith("l p q r, shift"):
            rows.append(tuple(map(int, line.split("[")[1].rstrip("]").split(","))))
    assert len(rows) == 11
    tests = [r"""default(recover,0);
test(l,p,q,r,h)={
 my(E=ellinit([0,-45*q,0,32*q*r,0]),S=[2,l,p,q,r]);
 my(A=vector(5,i,elllocalred(E,S[i])));
 if(vector(5,i,A[i][2])!=[6,7,5,3,6],error("type"));
 if(vector(5,i,A[i][4])!=[2,3,1,2,2],error("component"));
 if(E.disc!=2^14*q^3*r^2*l^3*p || ellap(E,l)!=1 || h!=3^(valuation(l^2-1,3)-1),error("input"));
 print([l,h,h+1])
};"""]
    expected = []
    for ell, p, q, r, h, *_ in rows:
        tests.append(f"test({ell},{p},{q},{r},{h});")
        expected.append(str([ell, h, h+1]))
    result = subprocess.run([gp, "-fq"], input="\n".join(tests+["quit", ""]),
                            capture_output=True, text=True, check=True)
    assert not result.stderr and result.stdout.splitlines() == expected, result
    print("Prime triples checked at 2, l, p, q, r. [l, H, improved rank-two lower bound]")
    print(result.stdout, end="")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    local()
    blocks()
    triples(sys.argv[1] if len(sys.argv) > 1 else "gp")
