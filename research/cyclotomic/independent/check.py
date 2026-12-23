"""Three independent computations, followed by comparisons with the old prefix."""
from pathlib import Path
import json
from lift import analytic
from regulator import regulator
import argparse

if not __debug__:
    raise RuntimeError("assertions required")
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument("--trits",type=int,default=27)
k=parser.parse_args().trits
if k<1: parser.error("precision must be positive")
MOD=3**k
A=analytic(k)
R=regulator(k)
assert R[0]%3 and A[0]%3
u=A[0]*pow(R[0],-1,MOD)%MOD
print("A",*A)
print("R",*R)
print("modulus",MOD,"unit",u)
print("signed determinant",(A[0]*R[1]-A[1]*R[0])%MOD)
old=json.loads((Path(__file__).resolve().parents[1]/"precision/extended.json").read_text())
m=3**min(k,24)
assert all((v-w)%m==0 for pair,prior in zip((A,R),old) for v,w in zip(pair,prior))
if u==2:
    print("first alternative odd square",(2*MOD-1)**2)
