"""Separate the unprefixed exceptions using the two direct row-15 ghosts."""
from collections import Counter
from pathlib import Path
from sys import argv

raw=Path(argv[2]).read_text().split()
assert len(raw)==4
seen=Counter()
for line in Path(argv[1]).read_text().splitlines():
    prefix,t,k,*_=line.split()
    if prefix not in ('1068','1132') or not t.startswith('2212'):continue
    i=0 if prefix=='1068' else 2
    X,Y=raw[i:i+2]
    k=int(k)
    h=next(h for h in range(20) if 729*3**h==k)
    assert t[45]=='1' and t[4:4+h]==t[24:24+h]=='0'*h
    out=[0]*731
    for j in range(20-h):
        for a in range(730//3**j+1):
            out[a*3**j]+=int(t[4+h+j])*int(X[2187+a])+int(t[24+h+j])*int(Y[2187+a])
    out[729]+=int(t[46])
    if any(v%3 for v in out[:730]):continue
    assert out[730]%3
    seen[int(prefix),k,730*3**h,out[730]%3]+=int(t[66:])
for key,n in sorted(seen.items()):print(*key,n)
