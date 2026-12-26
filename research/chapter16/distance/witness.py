"""Exact witnesses with and without fixed pivots inside the 75-degree set."""
import sys
from pathlib import Path
from itertools import combinations
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'capacity'))
from check import profiles,dist,packed

P={120,119,116,109,94,63}
A={44,*range(47,121)}
Q=[44,47,51,53,54,57,60,61,63,71,75,76,79,89,92,93,101,106,109,114,120]
R=[44,47,48,51,53,54,56,57,60,61,63,68,73,74,79,82,83,94,109,116,119,120]
M=packed(6)
assert [list(r[:-1]) for r in M]==[list(map(int,r)) for r in (Path(__file__).resolve().parents[2]/'chapter15/sixbit/matrix.txt').read_text().splitlines()]
C={i:sum(v<<k for k,v in enumerate(c)) for i,c in enumerate(zip(*M))}
assert set(Q)<A and P<set(R)<A
assert {i for i in C if i>=64 and len({r[i] for r in M})>1}==set(range(64,121))
assert all(r[d]==t[d] for r,t in zip(M[::2],M[1::2]) for d in range(64,121))
if __name__=="__main__":
    for B in [P,Q,R,A]:
        r,s,p=profiles(6,C,B)
        assert min(p)==p[3]==240
        print(len(B),r[:3]+s[3:],p)
        if B in (Q,R):
            T=[sum(row[d]<<i for i,d in enumerate(B)) for row in M]
            hist=Counter((x^y).bit_count() for x,y in combinations(T,2))
            assert min(hist)==6 and sum(hist.values())==2016
            print('distance counts',sorted(hist.items()))
            print('low degrees',sorted(d for d in B if d<64))
            print('sibling distances',[(T[i]^T[i+1]).bit_count() for i in range(0,64,8)])
