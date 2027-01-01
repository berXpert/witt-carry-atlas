#!/usr/bin/env python3
"""Reproduce Family 389 VII.B-inspired involution ranks from pinned Atlas ledgers.
No network, Lean build, or Witt arithmetic recomputation; use Python 3.10+.
"""
import argparse
import hashlib
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ATLAS = "e11205190e3b1454f0d5f5bb19f906445ddb5986"
PIN = "3431ca3ef9da81dd6b1ae3fa6782a515b2a8cecd"
NEG = str.maketrans("12", "21")

def neg(w):
    return w.translate(NEG)

def canonical(w):
    return min(w, neg(w))

def flip(w, cut):
    return neg(w[:cut]) + w[cut:]

def read_ledger(path):
    b = path.read_bytes()
    assert hashlib.sha1(b"blob " + str(len(b)).encode() + b"\0" + b).hexdigest() == PIN
    rows = b.decode().splitlines()
    assert rows[0] == "word m positive negative F G"
    out = {}
    for line in rows[1:]:
        w, *v = line.split()
        m, p, q, f, g = map(int, v)
        assert len(w) == 15 and w[-1] == ("1" if p > q else "2")
        assert min(f, g) == 7*m < max(f,g) < 8*m
        assert min(p,q) == 2*m < max(p,q)
        out[w] = m,p,q,f,g
    assert len(out) == 1008
    return out

def extend(data):
    """Use Chapter16 descendants28/check.py's published transfer, not fresh ghosts."""
    result = {}
    for w,(m,p,q,f,g) in data.items():
        for t in "12":
            same = (w[-1] == t)
            a,b = (6*m if same else f),4*m
            if t == "2":
                a,b = b,a
            u,v = (14*m,8*m+g) if same else (8*m+f,14*m)
            result[w+"0"+t] = 2*m,a,b,u,v
    return result

def classify(data):
    R,N = set(),set()
    for w,(m,p,q,f,g) in data.items():
        M,P,Q,F,G = data[neg(w)]
        assert (f > g) == (F > G)
        a,A = max(f,g),max(F,G)
        if m != M:
            assert (a-A)*(m-M)>0
        if a != A:
            R.add(w)
        if a*M != A*m:
            N.add(w)
    assert N <= R
    for S in (R,N):
        assert all(neg(w) in S for w in S)
    return R,N

def phase_matrix(weights, cut, phase):
    """Matrix of R in canonical sign-orbit bases, with columns the + or - basis.
    Read only canonical prefix rows. For a non-fixed suffix pair, add/subtract
    its two columns. Fixed suffix or prefix orbits appear only in + phase.
    phase=0 keeps the unreduced original matrix as a cross-check.
    """
    mat = defaultdict(dict)
    for w,v in weights.items():
        p,s = w[:cut],w[cut:]
        if phase:
            if p != canonical(p) or (phase == -1 and (p==neg(p) or s==neg(s))):
                continue
            c = canonical(s)
            v *= 1 if s == c else phase
            s = c
        z = (mat[p].get(s,0) + v) % 3
        if z:
            mat[p][s] = z
        else:
            mat[p].pop(s,None)
    return dict(mat)

def rank(rows):
    """Exact sparse elimination modulo three; arbitrary column labels."""
    pivots = {}
    for row in rows:
        row = row.copy()
        while row:
            j = min(row)
            d = row[j]
            if j not in pivots:
                pivots[j] = {k:(d*v)%3 for k,v in row.items()}
                break
            for k,v in pivots[j].items():
                x = (row.get(k,0)-d*v)%3
                if x:
                    row[k] = x
                else:
                    row.pop(k,None)
    return len(pivots)

def signatures(R,N,cut):
    D = R-N
    maps = [{w:1 for w in R}, {w:1 for w in N}, {w:1 for w in D},
            ({w:1 for w in N} | {w:2 for w in D})]
    out={}
    for name,phase in (("even",1),("odd",-1),("total",0)):
        M = [phase_matrix(W,cut,phase) for W in maps]
        X,Y = M[:2]
        horizontal = [{("R",s):a for s,a in X.get(p,{}).items()} |
                      {("N",s):a for s,a in Y.get(p,{}).items()}
                      for p in X.keys()|Y.keys()]
        vertical = list(X.values())+list(Y.values())
        out[name] = [rank(m.values()) for m in M] + [rank(horizontal),rank(vertical)]
    assert all(a+b==c for a,b,c in zip(out["even"],out["odd"],out["total"]))
    return out

def seed_certificate(data):
    U=set()
    Z=defaultdict(set)
    M=defaultdict(set)
    for w,(m,p,q,f,g) in data.items():
        m2,p2,q2,f2,g2 = data[neg(w)]
        key=("F" if f>g else "G")+w[-1]
        a,b=max(f,g),max(f2,g2)
        if m != m2:
            U.add(w)
            if a*m2 != b*m:
                Z[key].add(w)
        elif a != b:
            M[key].add(w)
    sets={"U":U}|{"Z"+k:S for k,S in Z.items()}|{"M"+k:S for k,S in M.items()}
    result={k:[len(S),sum(flip(w,10) not in S for w in S)] for k,S in sorted(sets.items())}
    assert result["U"]==[184,0]
    assert len(Z)==len(M)==4
    assert all(result["Z"+k]==[4,0] and result["M"+k]==[159,99] for k in Z)
    return result

def expanded_controls(path,old):
    """Only 12 published sample parents (one four-word batch per root class).
    Never represents the full 320-parent expanded population.
    Independently compare all 24 listed children to the recurrence.
    """
    a,b={},{}
    for line in path.read_text().splitlines():
        parts=line.split()
        if len(parts)!=7 or len(parts[0]) not in (15,17) or set(parts[0])-set("012"):
            continue
        w,*vals=parts
        (a if len(w)==15 else b)[w]=tuple(map(int,vals[:5]))
    assert len(a)==12 and len(b)==24 and extend(a)==b
    assert not (a.keys()&old.keys())
    groups=defaultdict(dict)
    for w,row in a.items():
        other=a[neg(w)]
        key="A" if row[0]==other[0] else "B" if max(row[1:3])<3*row[0] else "C"
        groups[key][w]=row
    assert {k:len(v) for k,v in groups.items()}=={"A":4,"B":4,"C":4}
    o={}
    for key,extra in sorted(groups.items()):
        r,n=classify(extend(old|extra))
        D=r-n
        o[key]={"counts":[len(r),len(n)],"cut10":signatures(r,n,10),
                "D_partial_flip_failures":sum(flip(w,10) not in D for w in D)}
        assert o[key]["cut10"]["total"][0]==18 and o[key]["cut10"]["total"][3]==19
    return o

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--ledger", type=Path, default=ROOT/"ledger.txt")
    ap.add_argument("--expanded", type=Path, default=ROOT/"endpoints.txt")
    args=ap.parse_args()
    data=read_ledger(args.ledger)
    result={"atlas_commit":ATLAS,"seed_certificate":seed_certificate(data)}
    if args.expanded.is_file():
        result["expanded_sample_controls"]=expanded_controls(args.expanded,data)
    for n,expected in ((15,(820,652)),(17,(1004,652)),(19,(1372,652))):
        R,N=classify(data)
        assert (len(R),len(N))==expected
        assert all(flip(w,10) in R-N for w in R-N)
        cuts={str(k):signatures(R,N,k) for k in range(1,n)}
        assert cuts["10"]["odd"][2]==0
        assert cuts["10"]["even"][:4] == ([8,8,2,8] if n==15 else [10,9,3,11])
        assert cuts["10"]["odd"][:4] == ([5,5,0,5] if n==15 else [6,6,0,6])
        result[str(n)]={"counts":[len(R),len(N)],"cuts":cuts}
        data=extend(data)
    print(json.dumps(result,indent=2,sort_keys=True))

if __name__ == "__main__":
    main()
