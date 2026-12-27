"""Rebuild the signed controls from the Atlas fast_suffix integer ghosts."""
from fractions import Fraction
from itertools import product
from subprocess import check_output
import sys


def controls():
    seed = "10220011"
    yield seed, 64, 73
    for size, a, b in [(0, 1143, 1305), (2, 3429, 3915)]:
        for digits in product("12", repeat=size):
            for c in "12":
                yield seed + "011" + "".join(digits) + "0" + c + c, a, b


def first(series):
    for i, x in enumerate(series):
        if x % 3:
            return i, 1 if x % 3 == 1 else -1
    raise ValueError(f"unresolved through {len(series)-1}")


def unit_power(row, d, sign, exponent):
    unit = [sign * x % 3 for x in row[d:]]
    power = [1] + [0] * (len(unit) - 1)
    for _ in range(exponent):
        power = [sum(power[i] * unit[k-i] for i in range(k+1)) % 3
                 for k in range(len(unit))]
    return power


def main(driver):
    jobs = list(controls())
    request = "".join(f"{word} {b} 2\n" for word, _, b in jobs)
    rows = check_output([driver], input=request, text=True).splitlines()
    if len(rows) != len(jobs):
        raise ValueError("wrong number of ghost replies")
    print("word,d,e,alpha,beta,lambda,I,coeff,J,rho,capA,capB")
    for (word, a, b), line in zip(jobs, rows):
        raw_a, raw_b = line.split()
        if len(raw_a) != b+1 or len(raw_b) != b+1:
            raise ValueError(f"wrong input precision at {word}")
        A, B = list(map(int, raw_a[:a+1])), list(map(int, raw_b))
        d, alpha = first(A)
        e, beta = first(B)
        if 8*d != 7*e or a-d != b-e:
            raise ValueError(f"unexpected slope or unmatched cutoffs at {word}")
        u8 = unit_power(A, d, alpha, 8)
        v7 = unit_power(B, e, beta, 7)
        for sign in (beta, -beta):
            j, coeff = first([beta**7 * v - sign * alpha**8 * u
                              for u, v in zip(u8, v7)])
            print(word, d, e, alpha, beta, sign, 8*d+j, coeff, j,
                  Fraction(j, d), a, b, sep=",")


if __name__ == "__main__":
    main(sys.argv[1])
