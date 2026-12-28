"""Recover all actual oriented words before packing, restricted to silent forms."""
from collections import Counter
from pathlib import Path
from subprocess import check_output
import sys
base=Path(sys.argv[1])
flip=str.maketrans('12','21')
wanted=Counter()
heads=set()
for row in Path('silent.txt').read_text().splitlines():
    index,t,k=row.split()
    w=''.join(str(int(c)+1) for c in f'{int(index):011b}')+t[:4]
    heads.add(w if w[0]=='1' else w.translate(flip))
    wanted[index,t[:66],k]+=int(t[66:])
positive={tuple(line.split()[:2]) for line in Path('positive.txt').read_text().splitlines()}
found=Counter()
for i in range(8):
    with (base/'21'/f'part{i}').open() as stream:
        rows=[r for r in stream if r[:15] in heads]
    forms=check_output([str(base/'form')],text=True,input=''.join(rows)).splitlines()
    assert len(forms)==2*len(rows)
    for j,r in enumerate(forms):
        key=tuple(r.split()[:3])
        if key not in wanted:continue
        w,s,g,d=rows[j//2].split()
        if j%2:w,s=w.translate(flip),str(3-int(s))
        both=(key[0],r.split()[1]+str(wanted[key])) in positive
        print(w,s,g,d,key[2],int(both))
        found[key]+=1
assert found==wanted
