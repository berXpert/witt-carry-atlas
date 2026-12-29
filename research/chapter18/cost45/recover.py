"""Return from aggregated forms to all original oriented sparse histories."""
from pathlib import Path
from collections import Counter,defaultdict
from itertools import product
from subprocess import run,PIPE,DEVNULL
import sys
root=Path(sys.argv[1])
flip=str.maketrans('12','21')
def read(name):
    a=Counter()
    for row in Path(name+'.txt').read_text().splitlines():
        index,t,k,result,n=row.split()
        assert result=='-1'
        a[index,t,k]+=int(n)
    return a
want=read('zero')
other=read('positive')
assert all(want[key]==n for key,n in other.items())
heads=set()
for index,t,k in want:
    w=''.join(str(int(c)+1) for c in f'{int(index):011b}')+t[:4]
    heads.add(w if w[0]=='1' else w.translate(flip))
found=Counter()
groups=defaultdict(set)
def route(rows):
    forms=run([str(root/'form')],text=True,input=''.join(rows),stdout=PIPE,stderr=DEVNULL,check=True).stdout.splitlines()
    assert len(forms)==2*len(rows)
    for j,r in enumerate(forms):
        key=tuple(r.split()[:3])
        if key not in want:continue
        w,s,g,d=rows[j//2].split()
        if j%2:w,s=w.translate(flip),str(3-int(s))
        assert w not in groups[d,key[2],g,s,int(key in other)]
        groups[d,key[2],g,s,int(key in other)].add(w)
        found[key]+=1
rows=[]
for i in range(8):
    with (root/f'part{i}').open() as stream:
        for line in stream:
            if not any(all(x=='*' or x==y for x,y in zip(line,h)) for h in heads):continue
            for letters in product('12',repeat=line.count('*')):
                w=line.replace('*','%s')%letters
                if w[:15] in heads:rows.append(w)
            if len(rows)>=8192:route(rows);rows=[]
if rows:route(rows)
assert found==want
for key,S in sorted(groups.items()):
    total=len(S)
    for i in range(44,0,-1):
        S={w[:i]+'*'+w[i+1:] if w[:i]+str(3-int(w[i]))+w[i+1:] in S else w for w in S}
    assert sum(2**w.count('*') for w in S)==total
    for w in sorted(S):print(*key,w)
