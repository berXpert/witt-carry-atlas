"""Recheck the strict relation and common exponent pairs at three split primes."""

from pathlib import Path
import ast
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ninth.compare import audit, nine  # also checks levels 1..8 at the original prime

ten = audit("character", 2133912762001, 10)
assert ten[:9] == nine
assert ten[-1] == (22143, 8278, 43036, 34034)
print("Both coefficient pairs and exponents agree through level nine.")

# Independent point arithmetic using PARI's Tate pairing, without the shifted divisor.
script = """
p=2133912762001; E=ellinit([-1156,0],p); P=[-2,48]; Q=[-16,120];
for(r=1,10, {
  m=3^r; B=ellmul(E,P,204*3^(10-r)); C=[-B[1],1600433065751*B[2]];
  print(lift(vector(2,j,vector(2,k,elltatepairing(E,[B,C][j],[P,Q][k],m)^((p-1)/m)))))
})
"""
out = subprocess.run([sys.argv[1], "-fq"], input=script, text=True,
                     capture_output=True, check=True)
assert not out.stderr, out.stderr
saved = Path(__file__).with_name("replay.txt").read_text().splitlines()[1::2]
for row, line in zip(saved, out.stdout.splitlines(), strict=True):
    matrix = ast.literal_eval(row.split("] ", 1)[0] + "]")
    assert matrix == [tuple(x) for x in ast.literal_eval(line)]
print("All 40 Miller symbols at the tenth-level prime agree with PARI.")
