"""Connect the exact E34 inputs to both extraction rules and the next-trit rule."""
import json
from pathlib import Path

from astra.carry import extend, product, quadratic, recover
from fricke import extract


def canonical(n, row):
    # B = sign * Theta / (opposite factors). Compute its low terms by
    # exact division at Y=1. Compare to the unreduced moment calculation.
    sign = (-1)**(n//2 + 1)
    moments = [sum(row), sum(i*x for i,x in enumerate(row)),
               sum(i*(i-1)//2*x for i,x in enumerate(row))]
    other = list(range(n-1, 0, -2))
    h = product(other, 2) if other else [1, 0, 0]
    b = []
    for j in range(3):
        q, r = divmod(sign*moments[j] - sum(h[i]*b[j-i] for i in range(1, j+1)), h[0])
        if r:
            raise ValueError("inexact division")
        b.append(q)
    # deg B <= deg D. All the factors are monic in Y.
    levels = list(range(n, 0, -2))
    d = product(levels, 2)
    return levels, [a - sign*row[-1]*c for a, c in zip(b, d)]


def main():
    rows = json.loads(Path(__file__).with_name("vela").joinpath("theta.json").read_text())
    previous = {}
    print("layer sign R0 R1 R2 raw coefficient modulus new_trit")
    for n in range(1, 9):
        row = rows[str(n)]
        if len(row) != 3**n:
            raise ValueError("wrong number of inputs")
        levels, rep = canonical(n, row)
        a = recover(levels, 2, rep)
        m = 3**len(levels)
        if a != quadratic(levels, rep) or a != extract(n, row)[-1]:
            raise ValueError(f"carry mismatch at {n}")
        digit = a // (m//3)
        if n >= 3:
            prior, old = previous[n-2]
            # S = (R_new - R_old)/D_old. Only three terms are needed.
            d = product(prior, 2)
            delta = []
            for j in range(3):
                q, r = divmod(rep[j]-old[j]-sum(d[i]*delta[j-i] for i in range(1, j+1)), d[0])
                if r:
                    raise ValueError("incompatible consecutive layers")
                delta.append(q)
            if extend(prior, n, 2, old, delta) != (digit, a):
                raise ValueError(f"next-trit mismatch at {n}")
        previous[n] = levels, rep
        print(n, '+' if n % 2 else '-', *rep, rep[2] % m, a, m, digit)


if __name__ == "__main__":
    main()
