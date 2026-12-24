"""Finite checks of the layer and local block arithmetic. No Selmer oracle."""


def places(ell, n):
    # Frobenius in (Z/3^(n+1))^*/+-1. Both primes are 1 mod 3.
    size, modulus = 3**n, 3**(n+1)
    order = 1
    while pow(ell, order, modulus) != 1:
        order *= 3
        assert order <= size
    return size // order


def check():
    print("n N b q g37 g1297 old lower-new upper-new")
    for n in range(13):
        N = 3**n
        b = sum(2*3**(i-1) for i in range(n-1, 0, -2))
        q = N - b
        assert 4*b == N - 2 + (-1)**n
        assert q >= b + 1
        r, s = (places(l, n) for l in (37, 1297))
        assert (r, s) == (min(N, 3), min(N, 27))
        if n <= 1:
            lo, hi = 2, r+s
        elif n <= 3:
            assert s == N and max(r, b) <= N//3 and b+1 <= q
            # The allowed 1297 block is T^b R_N. Its bottom b+1
            # places map into the old obstruction image at 1297.
            assert N-(b+1) >= r and 2 <= b
            lo, hi = r+b+1, r+q
        else:
            assert max(b, r, s) <= N//3 < q
            assert (r, s) == (places(37,n-1), places(1297,n-1))
            lo = hi = b+r+s
        assert lo % 2 == hi % 2 == 0
        if n < 6:
            assert (lo, hi) == [(2,2),(2,6),(6,10),(10,24),(50,50),(90,90)][n]
        print(n,N,b,q,r,s,b,lo,hi)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    check()
