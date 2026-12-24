"""Combine the rank witnesses and signed degrees using the finite-layer formulas."""
import csv
from pathlib import Path

signed = Path(__file__).resolve().parents[1]


def dimensions(plus, minus, rank):
    values = []
    r = u = 0
    for n in range(1, 6):
        r, u = u + 2*3**(n-1), r  # top and opposite local block lengths
        k, other = (plus, minus) if n%2 else (minus, plus)
        if min(r, u) < min(k, other)-2:
            values.append(None)
            continue
        dimension = min(r + other, u + k)
        assert min(k, r+2-u) <= dimension-u <= k
        assert dimension >= rank
        values.append(dimension-rank)
    return values


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    degrees = {}
    for file in ("atlas/atlas.csv", "unit-tests/comparison.csv"):
        with (signed/file).open() as rows:
            for row in csv.DictReader(rows):
                d = int(row["d"])
                assert d not in degrees
                degrees[d] = int(row["lambda_plus"]), int(row["lambda_minus"])
    assert len(degrees) == 74 and max(map(max, degrees.values())) < 18
    gains = sorted(int(s.split()[-1]) for s in
                   (signed/"cubictower/proof.txt").read_text().splitlines() if s.startswith("d = "))
    assert gains == [299, 731, 1073, 1178]
    zeros = sorted(gains+[323])
    assert f"primitive zeros in 74 twists, order 3 {zeros} order 9 []" in (
        signed/"delays/cross.txt").read_text().splitlines()
    print("constant, gain two, gain four", len(degrees)-len(zeros), len(gains), 1)
    for d in gains:
        k, m = degrees[d]
        assert m == 2 and k == (6 if d == 731 else 4)
        print(d, k, m, "Sha[3] dimensions n=1..5", dimensions(k, m, 4))
    lines = (signed/"degree20/replay.txt").read_text().splitlines()
    for d in (1208395, 1299163):
        i, = [j for j,s in enumerate(lines) if s.startswith(f"d {d} central 0 ")]
        row = lines[i+4].split()
        k, m = int(row[4]), int(row[7])
        assert k == 20 and m == (6 if d == 1208395 else 4)
        start = 3 if m == 6 else 2
        print(d, k, m, f"Sha[3] dimensions given rank two n={start}..5",
              dimensions(k, m, 2)[start-1:])
