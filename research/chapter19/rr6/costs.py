"""Witnesses against two fixed linear measurements, even at x=s=1."""
from math import comb
from pathlib import Path
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError("enable assertions")

rows = (Path(__file__).resolve().parents[1]/'rr5/ghost/rows.txt').read_text().splitlines()
words = {}
for line in rows:
    w,x,s,p,h,L = line.split()
    if x==s=='1' and int(h)>=32805:
        words.setdefault((int(h),int(L)),w)
assert len(words)==6


def jet(w):
    a,b = check_output([sys.argv[1]],input=w+' 10962 2\n',text=True).split()
    assert len(a)==len(b)==10963
    return tuple({i:int(v) for i,v in enumerate(r[:end+1]) if v!='0'}
                 for r,end in zip((a,b),(6588,10962)))


def substitute(series,end,d,c):
    # t -> t(1+c t^d); strip the Frobenius power before expanding.
    out = {}
    for i,v in series.items():
        q = 1
        while i%(3*q)==0:
            q *= 3
        for k in range((end-i)//(q*d)+1):
            j = i+q*d*k
            out[j] = (out.get(j,0)+v*comb(i//q,k)*c**k)%3
    return {j:t for j,t in out.items() if t}


deep = {}
background = None
for (h,L),w in sorted(words.items()):
    if h==32805:
        continue
    d = 8 if h==32808 else 2
    a,b = jet(w)
    pairs = []
    for c in range(3):
        u,v = substitute(a,6588,d,c),substitute(b,10962,d,c)
        pairs.append((u.pop(6588,0),v.pop(10962,0)))
        if not c:
            initial = u,v
        assert (u,v)==initial
    print(w,h,L,d,*pairs)
    if h>=32832:
        if background is None:
            background = initial
        assert initial==background
        for i,j in pairs:
            assert deep.setdefault((i,j),(h,L))==(h,L)
    else:
        assert {(j-i)%3 for i,j in pairs}=={0,1,2}
        assert all((pairs[0][i]+pairs[1][i]+pairs[2][i])%3==0 for i in (0,1))
assert len(deep)==9
assert len({(v-u)%3 for u,v in deep if deep[u,v]==(32856,2)})==1
assert all(len({value for (u,v),value in deep.items() if (v-u)%3==d})==1 for d in range(3))
