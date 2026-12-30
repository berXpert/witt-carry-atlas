"""Replay all eligible Cartier orders at x=1 through k=12."""
import argparse
import hashlib
import subprocess
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from cartier.check import predict

LEVELS = (3, 4, 6, 7, 9, 10, 12)
CASES = [(k, h) for k in LEVELS for h in range(1, k)]
HEADER = ("k h d u_d p1 p2 u_p2 pred_c0 c1 left right lead plus lead_plus "
          "ord_pos coeff_pos ord_neg coeff_neg sha256")
ARCHIVE = HERE / "rows.txt"


def measure(k, h, data):
    cap = 8*3**k
    assert len(data) == cap+2 and data[-1:] == b"\n"
    f = data[:-1]
    assert not f.strip(b"012") and not f[1::2].strip(b"0")
    d = len(f) - len(f.lstrip(b"0"))

    def head(r):
        part = f[r::3]
        delta = len(part) - len(part.lstrip(b"0"))
        if delta == len(part):
            raise ValueError(("residue class not visible", k, h, r, cap))
        return 3*delta + r

    def first(a, b):
        # Degree 3j+2 of (s^3 + a s^2 + b s) A, including u[-1] = 0.
        for j in range((cap-1)//3+1):
            i = 3*j
            left = f[i-1] if j else 0
            value = (left + a*f[i] + b*f[i+1]) % 3  # ASCII '0' is 0 mod 3.
            if value:
                return j, value
        raise ValueError(("Cartier order not visible", k, h, a, b, cap))

    p1, p2 = head(1), head(2)
    c, lead = first(0, -1)
    return (k, h, d, f[d]-48, p1, p2, f[p2]-48, predict(k, h)[1],
            c, f[3*c-1]-48, f[3*c+1]-48, lead, *first(0, 1),
            *first(1, -1), *first(-1, -1), hashlib.sha256(f).hexdigest())


def check(rows):
    older = (HERE.parent / 'review/centers.txt').read_text().splitlines()
    assert len(older) == 55 and [r[:2] for r in rows] == CASES
    for row in rows:
        (k, h, d, u, p1, p2, v, c0, c1, left, right, lead,
         plus, lp, pos, sp, neg, sn, digest) = row
        q = 3**k
        assert d == 4*q and u == 2
        assert len(digest) == 64 and bytes.fromhex(digest).hex() == digest
        assert d <= p1 == 3*c1+1 < p2 <= 8*q and p2 % 3 == 2 and p1 % 2 == p2 % 2 == 0
        assert left == 0 and right in (1, 2) and lead == (-right) % 3
        assert (plus, lp) == (c1, right)
        assert (pos, sp, neg, sn) == (d//3, u, d//3, (-u) % 3)
        assert c0 == predict(k, h)[1]
        assert 3*c0 <= 47*q//9+4 < 6*q-3**h-2 <= 3*c1
        gap = 10 if h == 2 else 4 if h == 3 or (h == 1 and k <= 4) else 16
        opposite = h == 3 or (h == 1 and k >= 6)
        assert p2-p1 == gap and v == (-right if opposite else right) % 3
        if k <= 10:
            old = list(map(int, older[k*(k-1)//2+h-1].split()))
            assert old[:2] == [k, h] and old[4] == c0
            assert old[8:] == [d, u, c1, lead, left, right]
    for k in LEVELS:
        group = [r for r in rows if r[0] == k]
        assert len({r[8] for r in group}) == len({r[7:9] for r in group}) == k-1
    final = [r for r in rows if r[0] == 12]
    multiplicity = Counter(r[7] for r in final)
    assert [r[1] for r in final if multiplicity[r[7]] > 1] == [4, 7, 10]
    assert multiplicity[906201] == 3


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--driver", type=Path, help="path to G4 ghosts executable")
    source.add_argument("--raw", type=Path, help="directory of saved ghosts outputs k{level}h{placement}")
    args = parser.parse_args()
    if not args.driver and not args.raw:
        title, *lines = ARCHIVE.read_text().splitlines()
        assert title == HEADER
        rows = []
        for line in lines:
            *numbers, digest = line.split()
            rows.append((*map(int, numbers), digest))
        check(rows)
        print("44 summaries checked, 33 historical matches, 11 distinct c1 at k=12")
        return
    rows = []
    print(HEADER, flush=True)
    for k, h in CASES:
        word = "1"*(2*h) + "2" + "1"*(2*(k-h)) + "2"
        if args.driver:
            data = subprocess.check_output([args.driver.resolve(), word, "1", str(8*3**k)])
        else:
            data = (args.raw / f"k{k}h{h}").read_bytes()
        rows.append(measure(k, h, data))
        print(*rows[-1], flush=True)
    check(rows)


if __name__ == "__main__":
    main()
