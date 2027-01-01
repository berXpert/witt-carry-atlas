"""Independent factorization check for the 81 centered F3 polynomials.
Input: centered-polys.json, low-first coefficients of G(z), A(s)=G(s**2).
Only computes finite-field geometric multiplicity counts of supplied carry polys.
"""
import json
from collections import Counter
from pathlib import Path
from sympy import Poly, symbols
from sympy.utilities.exceptions import SymPyDeprecationWarning
import warnings
warnings.filterwarnings("ignore", category=SymPyDeprecationWarning)
z=symbols("z")
raw=json.loads(Path(__file__).with_name("centered-polys.json").read_text())
assert len(raw)==81 and len(set(raw))==81
spectra=[]
for record in raw:
    assert len(record)==122 and record[-1]=='2'
    G=Poly.from_list(list(map(int,record[::-1])),z,modulus=3)
    lead, fac=G.factor_list()
    assert int(lead)%3==2
    geom=[]
    for q,k in fac:
        d=q.degree()
        if q.TC()==0:
            assert d==1
            geom.append((1,2*k))
        else:
            norm=((-1)**d*int(q.TC()))%3
            if norm==1:
                geom.extend([(d,k),(d,k)])
            else:
                assert norm==2
                geom.append((2*d,k))
    assert sum(d*k for d,k in geom)==242
    layers=[]
    for m in range(1,20):
        roots=Counter()
        for d,k in geom:
            if m%d==0: roots[k]+=d
        h=tuple(sum(v for e,v in roots.items() if e>=k) for k in range(1,max(roots,default=0)+1))
        layers.append(h)
    spectra.append(layers)
records=json.loads((Path(__file__).resolve().parents[1]/"curve/spectra.json").read_text())["records"]
assert [r["G"] for r in records]==raw
assert [r["hist"] for r in records]==[[list(h) for h in layers] for layers in spectra]

def count(m):
    simply=len({tuple(h[0] if h else 0 for h in p[:m]) for p in spectra})
    weighted=len({tuple(sum(h) for h in p[:m]) for p in spectra})
    graded=len({tuple(p[:m]) for p in spectra})
    return simply,weighted,graded
for m in range(1,20): print(m,*count(m))
assert count(19)==(67,80,81) and count(18)[2]==80
print("PASS: independent factorization in z confirms the claimed counts")
