"""Reconcile signed Chapter 18 controls and check the seed by difference rows."""
import csv
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SEED = "10220011"


def seed_check():
    Machine = run_path(str(ROOT / "exploration/coverage08.py"))["Machine"]
    machine = Machine(73)
    state = machine.root
    for digit in SEED:
        state = machine.step(state)[int(digit)]
    a = machine.lift(state[0])
    b = [(y-x) % 3 for x, y in zip(a, machine.lift(machine.step(state)[0][0]))]
    assert not any(a[:63]) and a[63:65] == (2, 2)
    assert not any(b[:72]) and b[72:74] == [2, 0]


def second_turn(driver):
    """Check the coefficient reversal at m=1, outside the frozen sample."""
    power = run_path(str(HERE / "arcs/check.py"))["power"]
    words = [SEED + "0110110110" + c + c for c in "12"]
    jobs = "".join(f"{word} 23409 2\n" for word in words)
    rows = subprocess.check_output([driver], input=jobs, text=True).splitlines()
    assert len(rows) == 2
    for c, row in zip((1, -1), rows):
        a, b = (list(map(int, part)) for part in row.split())
        assert len(a) == len(b) == 23410
        assert not any(a[:20412]) and a[20412] == 2
        assert not any(b[:23328]) and b[23328] == (-c) % 3
        x = power(a[20412:20494], 8, 3)
        y = power(b[23328:], 7, 3)
        assert [(v+c*u) % 3 for u, v in zip(x, y)] == [0]*81 + [(-c) % 3]
        assert (y[0]-c*x[0]) % 3 == c % 3


def replay():
    with tempfile.TemporaryDirectory() as scratch:
        driver = Path(scratch) / "ghost"
        flags = []
        if shutil.which("brew"):
            result = subprocess.run(["brew", "--prefix", "gmp"], text=True, capture_output=True)
            if result.returncode == 0:
                prefix = Path(result.stdout.strip())
                flags = [f"-I{prefix}/include", f"-L{prefix}/lib"]
        subprocess.run([os.getenv("CXX", "c++"), "-O3", "-std=c++17",
                        ROOT / "exploration/fast_suffix.cpp", *flags, "-lgmp", "-o", driver],
                       check=True)
        second_turn(driver)
        for folder, saved, args in (("returns", "predicted.csv", [driver]),
                                    ("arcs", "expected.txt", [])):
            path = HERE / folder
            output = subprocess.check_output([sys.executable, "-B", path / "check.py", *args],
                                             text=True)
            assert output == (path / saved).read_text(), f"Replay mismatch in {folder}"


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    replay()
    seed_check()
    with (HERE / "returns/predicted.csv").open() as f:
        predicted = list(csv.reader(f))[1:]
    with (HERE / "arcs/expected.txt").open() as f:
        next(f)
        observed = []
        for line in f:
            row = line.split()
            assert row[10] == "quotient"
            del row[10]
            observed.append(row)
    words = {SEED} | {SEED+"011"+q+"0"+c+c
                      for q in ("", "11", "12", "21", "22") for c in "12"}
    assert len(predicted) == 22
    assert {(r[0], int(r[5])) for r in predicted} == {
        (w, s) for w in words for s in (-1, 1)}
    assert sorted(predicted) == sorted(observed)
    print("Seed jets agree through 64 and 73. All 22 signed rows agree. Second-turn signs verified.")


if __name__ == "__main__":
    main()
