"""Compare the two finite Lean inputs with the 81 by 81 pass matrices."""
import csv
from pathlib import Path
import re
import sys

def signatures(path, partners):
    with path.open(encoding="utf-8") as stream:
        matrix = [list(map(int, row)) for row in csv.reader(stream)]
    assert len(matrix) == 81 and all(len(row) == 81 for row in matrix)
    assert all(b in (0, 1) for row in matrix for b in row)
    byte = [sum(row[p] << (7 - j) for j, p in enumerate(partners)) for row in matrix]
    assert len(set(byte)) == 81
    inverse = [0] * 256
    for x, b in enumerate(byte):
        inverse[b] = x
    assert [inverse[b] for b in byte] == list(range(81))
    return byte, inverse

def check(data, module):
    source = module.read_text(encoding="utf-8")
    for name, file, partners in (
        ("ordinary", "7000.csv", (3, 15, 17, 25, 41, 46, 55, 56)),
        ("modular", "81.csv", (2, 3, 4, 5, 19, 25, 32, 43)),
    ):
        for suffix, expected in zip(("Bytes", "Inverse"), signatures(data / file, partners)):
            match = re.search(r"def " + name + suffix + r" : List Nat :=\s*\[([\d,\s]+)\]", source)
            assert match and list(map(int, match[1].split(","))) == expected
        print(name, "81 signatures and the 256 inverse entries match")

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions must be enabled")
    check(Path(sys.argv[1]), Path(sys.argv[2]))
