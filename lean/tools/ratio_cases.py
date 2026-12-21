"""Compare 10.1 predictions against the GMP ghost solver in ratios/rational/direct.cpp."""

import argparse
import subprocess
from pathlib import Path


def cases():
    for word, m, n in [("121", 6, 12), ("12", 4, 6), ("11011", 18, 30)]:
        for k in (1, 2):
            scale = 2**k * m
            tau = 8 * (scale - m) + 3 * n
            lam = 10 * scale + tau
            start = word + "0" + "10" * k
            yield start + "1101011", 54 * scale, 12 * tau
            if 4 * tau > 27 * scale:
                yield start + "110101", 4 * tau, 54 * scale
            yield start + "1222011", 54 * scale, 6 * lam
            yield start + "122201", 2 * lam, 54 * scale

    for s in range(2, 9):
        for word, m, n in [("12011", 18, 24), ("1", 2, 4), ("11", 5, 6)]:
            yield word + "0" * s, m, min(3 * n, 5 * m) + 2 * (s - 2) * m

    # Contrasting endpoints and the excluded equal-sign crossing.
    yield "121010110", 84, 216
    yield "1010110", 29, 72
    yield "10101101011", 216, 348
    yield "10101222011", 216, 414
    yield "1101100", 18, 96


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("direct", type=Path, help="compiled GMP solver")
    args = parser.parse_args()
    expected = "".join(f"{w} {d} {e}\n" for w, d, e in cases())
    result = subprocess.run(
        [args.direct.resolve()], input=expected, text=True, stdout=subprocess.PIPE, check=True
    )
    if result.stdout != expected:
        raise SystemExit("Ghost output differs from the predicted order pairs")
    print(f"Verified {len(expected.splitlines())} order pairs by direct Witt computation")


if __name__ == "__main__":
    main()
