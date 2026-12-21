"""Render the rational exit data for kernel checking. No search or proof generation."""
import argparse
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT.parent / "ratios/rational/exits.csv"
LEAN = ROOT / "WittCarryAtlas/Ratios/ExitRows.lean"


def row(record):
    pattern = record["pattern"]
    if not pattern.startswith("E") or set(pattern) - {"F", "E"}:
        raise ValueError(pattern)
    path = []
    for block in record["inverse_steps_between_swaps"].split():
        k = int(block[1:])
        if k < 1 or block[0] not in "FE":
            raise ValueError(block)
        h = k - 1 if block[0] == "F" else k
        path.append(f"({block[0]},{h})")
    a, b, d = (int(record[key]) for key in ("A", "B", "divisor"))
    return f"  ([{','.join(pattern)}], [{','.join(path)}], {a}, {b}, {d})"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    with CSV.open(newline="") as stream:
        data = ",\n".join(row(record) for record in csv.DictReader(stream))
    source = LEAN.read_text()
    before, rest = source.split("def table : List Row := [\n")
    _, after = rest.split("\n]\n", 1)
    updated = before + "def table : List Row := [\n" + data + "\n]\n" + after
    if args.check:
        if source != updated:
            raise SystemExit("Exit data differs from exits.csv")
        print("Exit data matches exits.csv")
    else:
        LEAN.write_text(updated)


if __name__ == "__main__":
    main()
