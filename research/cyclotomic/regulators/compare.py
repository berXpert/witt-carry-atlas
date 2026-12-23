"""E34 regulator and signed determinant replay. Run from any working directory."""
import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from astra.carry import recover
from fricke import extract
from verify import canonical
from vela.symbols import measure, moment

MOD = 3**10


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def run_gp(path, script):
    p = subprocess.run([path, "-fq", "-s", "192M", str(HERE / script)],
                       capture_output=True, input="", text=True, check=True)
    # GP may report an error but return a zero exit status.
    if p.stderr.strip():
        raise RuntimeError(p.stderr)
    return p.stdout


def arithmetic():
    folder = HERE.parent / "heights"
    data = subprocess.check_output([sys.executable, "-B", str(folder / "bernardi.py")], text=True)
    require(data == (folder / "replay.txt").read_text(), "Bernardi transcript mismatch")

    def read(label):
        line, = [s for s in data.splitlines() if s.startswith(label + " ")]
        return list(map(int, line[len(label):].split()))

    h, w = read("B"), read("W")
    v = read("Reg(omega,eta)")
    c, = read("c mod 3^10")
    a, b = read("Reg(omega,Fomega)/9 mod 3^10")
    # log(1+3)/3, omitted j>=25 have j-1-v_3(j) >= 10.
    t = sum(Fraction((-3)**(j-1), j) for j in range(1, 25))
    ell = t.numerator * pow(t.denominator, -1, MOD) % MOD
    unit = pow(ell, -2, MOD)
    R = [(2*a+6*b)*unit % MOD, (2*a-2*b)*unit % MOD]
    print("log(4)/3 and inverse square mod 59049", ell, unit)
    print("de Rham regulator / 9", a, b)
    print("signed regulator", *R)
    return [h, w, v, c, [a, b], R]


def layers(rows):
    archive = json.loads((HERE.parent / "vela/theta.json").read_text())
    require(len(rows) in (8, 10), "incomplete layer input")
    outputs = []
    print("n sign r0 r1 r2 u0 u1 raw corrected modulus")
    for n, row in enumerate(rows, 1):
        require(len(row) == 3**n and all(type(x) is int for x in row), "bad row")
        if n <= 8:
            require(row == archive[str(n)], f"archived symbol mismatch {n}")
        b = 3**(n+1)
        h = next(i for i in range(len(row)) if 18496*pow(4, i, b) % b in (1, b-1))
        require(all(x == row[(h-i) % len(row)] for i, x in enumerate(row)), "reflection")
        require(sum(row) == 0 and moment(row, 1) % len(row) == 0, "lower terms")
        if n >= 2:
            d = len(row)//3
            older = rows[n-3] if n >= 3 else [0]
            require([sum(row[j::d]) for j in range(d)] == [-x for x in older]*3, "trace")
        value, m = measure(n, row)
        idx, rem = canonical(n, row)
        require(recover(idx, 2, rem) == value == extract(n, row)[-1], "extraction")
        outputs.append(value)
        if n > 8:
            raw = json.dumps(row, separators=(",", ":")).encode("ascii")
            print("SHA256 of compact JSON row", n, sha256(raw).hexdigest())
    return outputs


def compare(A, R, d):
    a, b = [x % d for x in A]
    x, y = [z % d for z in R]
    det = a*y-b*x
    scalar = a*pow(x, -1, d) % d
    print("mod", d, "A", a, b, "R", x, y, "det mod", det % d, "scalar", scalar)
    require(det % d == 0 and scalar == 2 and (b-scalar*y) % d == 0, "disagreement")
    if d >= 9:
        require((-a*y-b*x) % 9 != 0, "minus sign control")
        require((a*x-b*y) % 3 != 0, "permutation control")


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--gp", help="path to PARI/GP for fresh external checks")
    args = p.parse_args()
    values = arithmetic()
    if args.gp:
        gp = json.loads(run_gp(args.gp, "crosscheck.gp"))
        rows = [json.loads(s) for s in run_gp(args.gp, "inputs.gp").splitlines()]
        print("Fresh GP heights and analytic data")
    else:
        gp = json.loads((HERE / "pari.json").read_text())
        rows = list(json.loads((HERE.parent / "vela/theta.json").read_text()).values())
        print("Archived GP data and Chapter 13.3 rows")
    require(gp == json.loads((HERE / "pari.json").read_text()), "PARI transcript")
    heights, analytic = gp
    require(values == heights, "independent arithmetic check")
    results = layers(rows)
    for i in range(len(rows)//2):
        d = 3**(i+1)
        pair = results[2*i:2*i+2]
        require(pair == [a % d for a in analytic], "derivative vs finite symbols")
        compare(pair, values[-1], d)
    compare(analytic, values[-1], MOD)


if __name__ == "__main__":
    main()
