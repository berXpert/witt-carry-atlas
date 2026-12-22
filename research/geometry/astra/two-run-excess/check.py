"""Check small seeds without packing, and optionally test the prefix windows."""
from itertools import product
import subprocess
import sys


def schoolbook(word, center, cap):
    """Ordinary integer ghosts with a fixed modulus and no symmetry input."""
    n = cap + 1
    modulus = 3**(len(word)+2)

    def multiply(a, b):
        out = [0]*n
        for i, x in enumerate(a):
            if x:
                for j in range(n-i):
                    out[i+j] += x*b[j]
        return [x % modulus for x in out]

    def cube(a):
        return multiply(multiply(a, a), a)

    t = [center, 1] + [0]*(n-2)
    outputs = [[1+center, 1] + [0]*(n-2)]
    tail = 1
    for i, digit in enumerate(word+"0", 1):
        q = 3**i
        tail += q * (int(digit) if digit != "2" else -1)
        t = cube(t)
        outputs = [cube(row) for row in outputs]
        result = []
        for k, x in enumerate(t):
            total = x + (tail if k == 0 else 0)
            total -= sum(3**j * a[k] for j, a in enumerate(outputs))
            value, remainder = divmod(total % modulus, q)
            if remainder:
                raise ArithmeticError((word, center, i, k))
            result.append(value % 3)
        outputs.append(result)
    return outputs[-1]


def scalar_windows():
    """Clear 3N in (2) before comparing with the two claimed terms."""
    count = 0
    for i in range(1, 16):
        p, n = 3**(i//2), 3**i
        stop = 6*p if i % 2 else 10*p//3
        lead = 4*p if i % 2 else 2*p
        second = 5*p if i % 2 else 3*p
        low = high = 1
        for k in range(1, stop):
            low, rem = divmod(low*(n+1-k), k)
            high, rem2 = divmod(high*(3*n+1-k), k)
            if rem or rem2:
                raise ArithmeticError((i, k))
            numerator = (high-3*low) % (9*n)
            for b in (1, -1):
                got = numerator * (b if k % 2 == 0 else 1)
                want = (-1)**i*b if k == lead else 0
                if k == second and i != 2:
                    want = -1
                if (got - 3*n*want) % (9*n):
                    raise ValueError((i, k, b))
                count += 1
    print(f"{count} scalar coefficients matched, both signs, indices 1 to 15")


def seed():
    # Each list includes all nonzeros through the stated inclusive cutoff.
    cases = [
        ("1", 5, [-2, 3, 4, -5]),
        ("11", 7, [-5, 6]),
        ("111", 11, [-6, 8, 10, 11]),
        ("1111", 17, [-12, -14, -15, 16, -17]),
        ("11111", 29, [-18, 24, 29]),
        ("111112", 51, [-45, 47, 48, -49, -50, 51]),
    ]
    for word, cap, signed in cases:
        row = schoolbook(word, 0, cap)
        wanted = [0]*(cap+1)
        for k in signed:
            wanted[abs(k)] = 1 if k > 0 else 2
        if row != wanted:
            raise ValueError((word, row, wanted))
        print(word, cap, *signed)


def direct(driver, w, c, cap):
    raw = subprocess.check_output([driver, w, str(c), str(cap)])
    if len(raw) != cap+2 or raw[-1:] != b"\n" or raw[:-1].strip(b"012"):
        raise ValueError("invalid replay output")
    return [x-48 for x in raw[:-1]]


def long_words(driver):
    for word in ("2"+"0"*27, "1120"*7):
        for c in (0, 1):
            if direct(driver, word, c, 64) != schoolbook(word, c, 64):
                raise ValueError((word, c))
    print("two long early-2 words matched schoolbook through 64 at both centers")


def add_power(out, a, power, sign):
    """Accumulate signed squares, cubes or fourth powers in characteristic 3."""
    n = len(out)
    for i, x in enumerate(a):
        if not x:
            continue
        k = i if power == 2 else 3*i
        if k >= n:
            break
        if power == 3:
            out[k] += sign*x
        else:
            for j in range(min(n-k, len(a))):
                out[k+j] += sign*x*a[j]


def compare(label, predicted, measured):
    for k, x in enumerate(predicted):
        if x % 3 != measured[k]:
            raise ValueError((label, k, x % 3, measured[k]))
    return len(predicted)


def prefixes(driver):
    data = {}
    even_count = odd_count = positions = 0
    for j in range(1, 7):
        r = 3**(j-1)
        for xs in product((1, -1), repeat=j-1):
            parent = "".join("11" if s == 1 else "12" for s in xs)
            odd = direct(driver, parent+"1", 0, 4*r-1)
            if xs:
                x, y = data[xs]
                # O' to <10p, p=r/3. The extra odd input through 4r-1
                # is used only for squaring in the wider even comparison.
                predicted = [0]*(10*r//3)
                add_power(predicted, x, 3, 1)
                add_power(predicted, x, 4, xs[-1])
                add_power(predicted, y, 2, -1)
                if j == 3:
                    predicted[3*r] -= 1
                positions += compare(parent+"1", predicted, odd)
                odd_count += 1
            for s in (1, -1):
                word = parent + ("11" if s == 1 else "12")
                even = direct(driver, word, 0, 6*r-1)
                if xs:
                    predicted = [0]*(6*r)
                    add_power(predicted, y, 3, 1)
                    add_power(predicted, y, 4, 1)
                    add_power(predicted, odd, 2, -s)
                    positions += compare(word, predicted, even)
                    even_count += 1
                data[xs+(s,)] = odd, even
    print(f"{len(data)} sign strings, {odd_count} odd and {even_count} even"
          f" update windows, {positions} positions matched")


def profiles(driver, last):
    # Check the entire inclusive window of (11), independently of its derivation.
    positions = paths = 0
    for m in range(1, last+1):
        q, scale = 3**(3*m+1), 3**m
        for h in range(1, m+1):
            a, b = 6*h-1, 6*(m-h)+3
            word = "1"*a+"2"+"1"*b+"2"
            cap = 5*q+6*scale
            row = direct(driver, word, 0, cap)
            expected = {5*q+i*scale: sign % 3 for i, sign in
                        [(2, -1), (3, -1), (4, 1), (5, 1), (6, 2*m-2+(h>1))]}
            for k, x in enumerate(row):
                if x != expected.get(k, 0):
                    raise ValueError((word, k, x, expected.get(k, 0)))
            positions += len(row)
            paths += 1
            print("profile", a, b, "through", cap, "endpoint", row[-1],
                  flush=True)
    print(f"{paths} profiles, {positions} positions matched")


if __name__ == "__main__":
    scalar_windows()
    seed()
    if len(sys.argv) > 1:
        long_words(sys.argv[1])
        prefixes(sys.argv[1])
        profiles(sys.argv[1], 4 if "--large" in sys.argv else 3)
