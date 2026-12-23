"""Check the 68-fold multiple and the CM scalar at each arithmetic precision."""

from strict import twice, plus, strict_pair, exponent


def times_point(p, k, m):
    low, high = (1, 0), p
    for bit in bin(k)[2:]:
        mid = plus(low, high, p, m)
        low, high = (twice(low, m), mid) if bit == "0" else (mid, twice(high, m))
    return low


def main():
    print("r 68-multiple numerator D power scalar divided exponent")
    for r in range(1, 62):
        N = 3**r
        mod = 3 * N
        x, _, a, u, _, b = exponent(r)
        point = strict_pair(a, mod)
        X, Z = times_point(point, 34, mod)
        assert Z == 0 and X == pow(u, 34**2, mod)
        D = pow(X, 512, mod)
        power = 4 * ((-1) ** r * 340 * x * pow(512 * 34**2, -1, N) % N)
        v = pow(D, power, mod)
        signed = (-1) ** r * b % N
        assert (v - 1) % 3 == 0 and (v - 1) % 9 != 0
        assert v == pow(-2, signed, mod)

        # Recover b from v=1+3d by a divided logarithm in integer arithmetic.
        def log_third(y):
            z = (y - 1) // 3
            out = 0
            for i in range(1, 2 * r + 2):
                k = i
                val = 0
                while k % 3 == 0:
                    k //= 3
                    val += 1
                out += (
                    (-1) ** (i + 1)
                    * pow(3, i - 1 - val, N)
                    * pow(z, i, N)
                    * pow(k, -1, N)
                )
            return out % N

        result = log_third(v) * pow(log_third(-2), -1, N) % N
        assert result == signed
        if r <= 7 or r in (12, 27, 54, 61):
            print(r, X, D, power, v, result)
    print("68-multiple, Artin scalar and exponent agreement through r=61")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    main()
