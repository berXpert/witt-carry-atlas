"""Test the 04e coefficient symmetry without using graph labels or predicted orders.

Recompute three consecutive zero readouts by integer ghosts. For a prefix z
the first three difference coordinates are x, j, u. Read u from the 04c
identity, independently of the repeated-digit formula under investigation.
"""
from argparse import ArgumentParser
from collections import Counter
from csv import DictReader
from itertools import product
from multiprocessing import Pool
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "ternary" / "pairs"))
from ghost import responses, order
from descending import difference_row, frobenius


def mul(a, b):
    """Truncated product modulo three, packed without coefficient carries."""
    size = len(a)
    bits = (4 * size).bit_length()
    mask = (1 << bits) - 1
    def pack(f):
        return sum(c << (bits * i) for i, c in enumerate(f))
    value = pack(a) * pack(b)
    return [(value >> (bits * i) & mask) % 3 for i in range(size)]


def sub(a, b):
    return [(x - y) % 3 for x, y in zip(a, b)]


def measure(z):
    cutoff = 32
    while cutoff <= 8192:
        rows = list(responses(z + "0", cutoff))
        x, y, t = rows[-3:]
        m = order(x)
        if m > cutoff:
            if any(y):  # K is already nonzero while x still vanishes.
                return None
            cutoff *= 2
            continue
        assert m > 0
        j = sub(y, x)
        k = sub(j, frobenius(x))
        # A nonzero coefficient inside the prefix can reject a word early.
        # Vanishing through a short cutoff never confirms a lower bound.
        if any(k[:4*m]):
            return None
        if cutoff < 6*m:
            cutoff = 6*m
            continue
        break
    else:
        raise ArithmeticError(f'Unresolved order for {z}')
    assert order(j) == 3*m and order(k) >= 4*m
    u = [(a + b) % 3 for a, b in zip(sub(t, y), mul(mul(x, j), y))]
    if order(u) < 6*m:
        return None
    # Test the proposed sufficient conditions separately. Never use them
    # to accept or reject a prefix. This pass uses four difference coordinates.
    source = None
    if z.endswith("0"):
        a, b, c, d = difference_row(rows[-4:])
        if (order(a) == m and order(b) >= 2*m and
                order(sub(c, frobenius(a))) > 4*m and
                order(sub(d, frobenius(b))) > 6*m):
            source = b[2*m]
            assert (k[4*m] + source) % 3 == 0 and u[6*m] == source
    return m, k[4*m], u[6*m], source


def report(label, measurements):
    counts = Counter()
    failed = []
    for z, (m, k, u, source) in measurements.items():
        counts["missing predecessor conditions"] += int(source is None)
        counts["zero K coefficient"] += int(k == 0)
        counts["s ends in zero"] += int(z.endswith("00"))
        if (k + u) % 3:
            failed.append((z, m, k, u))
    print(label, "qualified", len(measurements), dict(counts),
          "symmetry failures", len(failed), "first failures (z,m,k,u)", failed[:5], flush=True)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--length", type=int, default=9)
    parser.add_argument("--jobs", type=int, default=1)
    args = parser.parse_args()
    if not __debug__ or args.length < 0:
        parser.error("Enable assertions and choose a nonnegative length")
    with (HERE / "descending.csv").open() as f:
        words = [row["word"] for row in DictReader(f)]
    prefixes = [w[:-2] for w in words]
    assert all(w.endswith(("11", "22")) for w in words)
    with Pool(args.jobs) as pool:
        sample = dict(zip(prefixes, pool.map(measure, prefixes, chunksize=4)))
        assert all(sample[z] is not None for z in prefixes)
        report("Selected prefixes", sample)
        print("Selected words", len(words), "digit mismatches",
              sum(int(w[-1]) != sample[w[:-2]][1] for w in words), flush=True)
        total = {}
        for length in range(args.length + 1):
            zs = ["".join(p) for p in product("012", repeat=length)]
            pending = [z for z in zs if z not in sample]
            hits = {z: sample[z] for z in zs if z in sample}
            hits.update((z, r) for z, r in zip(pending, pool.imap(measure, pending, chunksize=8))
                        if r is not None)
            report(f"Length {length} of {len(zs)}", hits)
            total.update(hits)
        report("Exhaustive", total)
        print("Qualified outside selected sample", len(total.keys() - sample.keys()))


if __name__ == "__main__":
    main()
