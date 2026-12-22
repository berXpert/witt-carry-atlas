"""Compare complete local prefixes with geometry/three_points.cpp."""
import itertools
import subprocess
import sys


def cases():
    for n in range(6):
        for digits in itertools.product("012", repeat=n):
            yield "".join(digits), 3**(n + 1) - 1
    for a, b, cap in [(5, 3, 432), (5, 9, 11664), (11, 3, 11664)]:
        yield "1"*a + "2" + "1"*b + "2", cap
    # Include long words with nonzero rows even at low caps.
    # At index 30 the reference's unsplit constant cube needs no 2
    # before index 5 to guarantee the 128-bit bound.
    for word in ("0"*28, "00002" + "0"*23, "1111" + "1120"*6):
        yield word, 19685


def main(driver, reference):
    total = 0
    for count, (word, cap) in enumerate(cases(), 1):
        raw = subprocess.check_output(
            [reference], input=f"{word or '-'} {cap}\n".encode())
        origin, _, centered, _ = raw.split()
        for c, wanted in enumerate((origin, centered)):
            row = subprocess.check_output([driver, word, str(c), str(cap)])
            if row != wanted + b"\n" or len(wanted) != cap + 1:
                raise ValueError((word, c, cap))
            total += len(wanted)
    print(f"{count} words at both centers, {total} coefficients matched")


if __name__ == "__main__":
    main(*sys.argv[1:])
