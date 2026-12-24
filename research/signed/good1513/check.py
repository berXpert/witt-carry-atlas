"""Verify range, modular moments and independent direct-twist checks."""
import argparse
from math import isqrt
from pathlib import Path
from subprocess import check_output, run
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "cyclotomic"))
from vela.symbols import solve


def main():
    if not __debug__:
        sys.exit("Enable Python assertions")
    parser = argparse.ArgumentParser()
    parser.add_argument("gp", default="gp", nargs="?")
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()

    lines = (HERE / "sweep.txt").read_text().splitlines()
    assert lines[0] == "p n four_linear four_quadratic coefficient"
    rows = [tuple(map(int, line.split())) for line in lines[1:]]
    primes = [p for p in range(3, 1001) if 1513 % p
              and all(p % i for i in range(2, isqrt(p) + 1))]
    assert [r[0] for r in rows] == primes
    for p, n, t, u, c in rows:
        assert n == 1 and t % p == 0 and u * pow(4, -1, p) % p == c
    assert [r[0] for r in rows if r[-1] == 0] == [5]
    assert len(primes) == 165 and sum(p > 31 for p in primes) == 156
    old = (HERE.parent / "sha1513" / "good.txt").read_text().splitlines()
    assert [line for line in old if line.split()[1] == "1"] == [
        f"{p} {n} {c}" for p, n, t, u, c in rows if p <= 31]

    with TemporaryDirectory() as temp:
        exe = Path(temp) / "symbols"
        run(["c++", "-std=c++17", "-Wall", "-Wextra", "-Werror", "-O3",
             HERE / "sweep.cpp", "-o", exe], check=True)
        out = check_output([exe] if args.full else [exe, "--quick"],
                           input=" ".join(map(str, solve())), text=True)
        limit = 1000 if args.full else 47
        assert out.splitlines() == lines[:1 + sum(p <= limit for p in primes)]
    print(f"C++ replay through {limit} matched. 156/156 units above 31 through 1000.")
    if args.full:
        gp = run([args.gp, "-fq", "-s", "128M", HERE / "control.gp"],
                 capture_output=True, check=True, text=True)
        assert not gp.stderr, gp.stderr
        assert gp.stdout.splitlines() == [
            line for line in lines[1:] if 37 <= int(line.split()[0]) <= 47]
        print("Direct PARI twist and tame enumeration matched at 37, 41, 43, 47.")


if __name__ == "__main__":
    main()
