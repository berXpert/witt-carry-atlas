"""Recompute manuscript exhibits from archived rows. No arithmetic backend needed."""
import argparse
import csv
import json
import re
from collections import Counter
from fractions import Fraction
from math import comb, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
C = HERE.parent / "cyclotomic"
S = HERE.parent / "signed"
MOD = 3**10


def rows(path):
    with path.open(encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def records(path):
    return [json.loads(line) for line in path.read_text().splitlines()]


def check_index():
    index = (HERE / "evidence.md").read_text().split("## Statement index")[1].split("## Reproducing")[0]
    covered = []
    for line in index.splitlines():
        if line.startswith("|") and "| C" in line:
            for label in line.split("|")[2].strip().split(", "):
                chapter, start, end = re.fullmatch(r"C(13|14)\.(\d+)(?:–(\d+))?", label).groups()
                covered.extend(f"C{chapter}.{n}" for n in range(int(start), int(end or start) + 1))
    register = (HERE.parent / "CONJECTURES.md").read_text()
    ids = re.findall(r"^\| (C(?:13|14)\.\d+) \|", register, re.M)
    frozen = {f"C{ch}.{n}" for ch, last in [(13, 95), (14, 79)] for n in range(1, last+1)}
    assert set(ids) >= frozen and Counter(covered) == Counter(frozen), "Check statement index"
    for doc in HERE.rglob("*.md"):
        for link in re.findall(r"\]\(((?:\.\.?/|https?://)[^)]+|[\w.-]+\.md(?:#[^)]+)?)\)", doc.read_text()):
            if "://" not in link:
                path, _, anchor = link.partition("#")
                target = doc.parent / path
                assert target.is_file(), (doc, link)
                if anchor:
                    headings = re.findall(r"^#+ (.*)$", target.read_text(), re.M)
                    slugs = [re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings]
                    assert anchor in slugs, (doc, link)


def quadratic():
    """Multiply shifted factors through degree two, then divide the prefix exactly."""
    output = []
    for line in (C / "trits.txt").read_text().splitlines()[1:]:
        n, sign, *data = line.split()
        n = int(n)
        p0, p1, p2, raw, corrected, modulus, _ = map(int, data)
        a, b, c = 1, 0, 0
        for i in range(n, 0, -2):
            k = 3**(i-1)
            top = comb(k, 2) + comb(2*k, 2)
            a, b, c = 3*a, 3*b + 3*k*a, 3*c + 3*k*b + top*a
        q0, r0 = divmod(p0, a)
        q1, r1 = divmod(p1 - b*q0, a)
        answer = p2 - b*q1 - c*q0
        assert r0 == r1 == 0 and a == modulus and p2 % a == raw and answer % a == corrected
        if n == 3:
            assert (a, b, c, q0, q1, answer) == (9, 90, 651, -2, 6, 128)
        output.append((n, sign, a, raw, corrected))
    assert len(output) == 8
    return output


def atlas():
    data = rows(C / "atlasextension/atlas.csv")
    inputs = rows(C / "twistatlas/arithmetic.csv") + rows(C / "atlasextension/arithmetic.csv")
    arithmetic = {int(row["d"]): row for row in inputs}
    by_d = {int(row["d"]): row for row in data}
    assert len(by_d) == len(data) == len(inputs) == len(arithmetic) == 94
    assert [r for r in data if r["source"] != "rank3"] == rows(C / "twistatlas/atlas.csv")
    counts = Counter()
    exceptions = []
    for d, row in by_d.items():
        ar = arithmetic[d]
        assert ar["basis_index"] == row["basis_index"] == "1"
        assert ar["rank"] == row["rank"] and row["absolute_trits"] == "10"
        f = Fraction(2 * prod(c for _, c in json.loads(ar["bad_factors"])), int(ar["torsion"])**2)
        assert f == Fraction(row["prefactor"]) and ar["sha2_order"] == row["sha2_order"]
        factor = f.numerator * pow(f.denominator, -1, MOD) % MOD
        expected = factor * int(ar["sha2_order"]) % MOD
        regulator = [int(ar["R_"+key]) for key in ("plus", "minus")]
        assert regulator == [int(row["R_"+key]) for key in ("plus", "minus")]
        analytic = [int(row["A_"+key]) for key in ("plus", "minus")]
        assert analytic == [x*expected % MOD for x in regulator], d
        if analytic != [x*factor % MOD for x in regulator]:
            exceptions.append(d)
        s = next(j for j in range(10) if any(x % 3**(j+1) for x in regulator))
        assert s == int(row["content_v3"]) == 10 - int(row["unit_trits"])
        assert int(row["unit"]) == expected % 3**(10-s)
        counts[int(ar["rank"]), s] += 1
    assert sorted(exceptions) == [82, 1513, 2329, 3026]
    assert [sum(counts[r, s] for s in range(3)) for r in range(4)] == [6, 4, 78, 6]
    assert [sum(counts[r, s] for r in range(4)) for s in range(3)] == [82, 9, 3]
    return by_d, [(r, *(counts[r, s] for s in range(3))) for r in range(4)]


def cubic(by_d):
    output = []
    for d, plus, minus in records(C / "atlasextension/layers.jsonl"):
        for sign, (degree, c1, c2, c3, result) in [("plus", plus), ("minus", minus)]:
            assert c1 % 9 == c2 % 9 == 0 and int(by_d[d]["lambda_"+sign]) == degree
            assert (c3 - (c1//3 if sign == "plus" else 0)) % 9 == result
            assert int(by_d[d]["A_"+sign]) % 9 == result
        output.append((d, plus[1], plus[3], plus[4], minus[4]))
    assert [d for d, _, raw, final, _ in output if raw != final] == [3502, 4199, 4669]
    assert {row[0] for row in output} == {d for d in by_d if by_d[d]["rank"] == "3"}
    return output


def signed(by_d):
    sample = rows(S / "criterion/replay.csv") + rows(S / "unit-tests/comparison.csv")
    quartic = {int(r["d"]): int(r["vQ"]) for r in sample}
    assert len(sample) == len(quartic) == 74
    assert set(quartic) == {d for d, r in by_d.items() if r["source"] in ("quartic", "unit-tests")}
    degrees = {d: tuple(int(by_d[d]["lambda_"+i]) for i in ("plus", "minus")) for d in quartic}
    assert sum(min(pair) > 2 for pair in degrees.values()) == 9
    chapter = (HERE / "chapter-14.md").read_text()
    for d in (299, 154, 257):
        valuations = tuple(int(by_d[d]["vA_"+i]) for i in ("plus", "minus"))
        assert f"| {d} | {valuations} | {degrees[d]} | {quartic[d]} |".replace(", ", ",") in chapter
    early = (S / "earlylayers/README.md").read_text()
    dims = [list(map(int, re.search(rf"^\| {d} \| (.*) \|$", early, re.M)[1].split("|"))) for d in (91, 97)]
    for n in range(1, 6):
        a, b = (row[n] for row in dims)
        if n >= 4:
            assert a == b == (3**n - 2 + (-1)**n)//4 + 30
        assert f"| {n} | {a} | {b} | {a-2} | {b-2} |" in chapter
    witness = []
    for line in (S / "fixedrank/replay.txt").read_text().splitlines():
        if line.startswith("d, n, b,"):
            _, n, b, old, shift, raw, degree = map(int, line.split()[-7:])
            assert b == (3**n - 2 + (-1)**n)//4
            assert raw < 3**n-1 and raw-b == old+shift == degree == 19692
            witness.append((n, "+" if n % 2 else "-", raw, b, degree))
    assert [row[0] for row in witness] == [10, 11]
    return witness


def retention():
    chapter = (HERE / "chapter-14.md").read_text()
    rows = (S / "retention/replay.txt").read_text().splitlines()[2:]
    fibres, table = set(), []
    for i, line in enumerate(rows, 1):
        k, ell, root, s0, w, primes, rank, weight = json.loads(line)
        assert k == i and (ell-1) % 3**(k+1) == 0 and weight >= 3**k
        assert s0 % ell == root and rank == len(set(primes)) == len(primes)
        D = 6*ell
        fibres.add(s0 + Fraction(D*D*w*w, 1+D*w*w))
        table.append((k, ell, w, rank+2, rank, weight))
    assert len(table) == 12 and len(fibres) == 10
    assert f"| Marked Hesse surface, $k=12$ | {table[-1][-1]:,} | $(0,0)$ |" in chapter
    return table


def excess():
    chapter = (HERE / "chapter-14.md").read_text()
    values, table = {}, []
    for line in (S / "excessone/replay.txt").read_text().splitlines():
        if not line.startswith("M n H "):
            continue
        M, n, H, raw, unit, length, degree, e = map(int, line.split()[-8:])
        b = (3**n-2+(-1)**n)//4
        assert degree == raw-b == H+e and unit in (1, 2)
        assert degree < length == 3**n-1-b
        key = (M, H, n % 2)
        assert key not in values
        values[key] = e
        table.append((M, "+" if n % 2 else "-", n, H, raw, unit, length, degree, e))
    assert len(values) == 4
    for M, H, parity in values:
        pair = f"({values[M,H,1]},{values[M,H,0]})"
        assert f"| Zywina, conductor {M} | {H} | ${pair}$ |" in chapter
    return table



def render():
    by_d, counts = atlas()
    sections = [
        ("13A · Quadratic extraction on 34", "Layer|Sign|Modulus|Raw|Corrected", quadratic()),
        ("13D · Scalar precision by rational rank", "Rank|10 trits|9 trits|8 trits", counts),
        ("13D · Cubic extraction", "Twist|Plus linear mod 27|Raw plus mod 9|Plus mod 9|Minus mod 9", cubic(by_d)),
        ("14E · Hesse curve at (270,137,1)", "Layer|Sign|Raised order|Opposite degree|Signed degree", signed(by_d)),
        ("14F · Marked Hesse fibres", "k|Mark|w|Eligible primes|Minor rank|Full weight", retention()),
        ("14F · Zywina witnesses", "Conductor|Sign|Layer|Weight|Raw order|Doubled trit|Precision|Degree|Excess", excess()),
    ]
    lines = ["# Numerical tables", "", "[Contents](README.md) · [Inputs and scope](evidence.md)", "",
             "Generated by `python3 research/manuscript/check.py --print` from the frozen records."]
    for title, header, data in sections:
        labels = header.split("|")
        lines.extend(["", "## " + title, "", "| " + " | ".join(labels) + " |", "|" + "---:|"*len(labels)])
        lines.extend("| " + " | ".join(map(str, line)) + " |" for line in data)
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions to check the draft")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--print", dest="show", action="store_true", help="print regenerated tables")
    args = parser.parse_args()
    generated = render()
    if args.show:
        print(generated, end="")
    else:
        check_index()
        assert generated == (HERE / "tables.md").read_text(), "Review --print against tables.md"
        print("174 claims mapped. Local file links, 94 vector comparisons and manuscript tables checked.")
