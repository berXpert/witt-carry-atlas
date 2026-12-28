from forms import descend
from pathlib import Path
from collections import Counter
counts=Counter()
for line in Path('../cost28/descend.txt').read_text().splitlines()[1:-3]:
    w,s,g=line.split()
    s=int(s)
    ext=w+str(s*int(g)%3)+str(s)
    n,path=descend(ext,3-s,1)
    assert path!='opposite'
    counts[int(g),n]+=1
print("previous",counts)
counts=Counter()
for line in Path('descent.txt').read_text().splitlines()[:-5]:
    w,s,g,d=line.split()
    d=int(d)
    assert w.startswith('1') and len(w)==31 and d in (0,1)
    for raw,t in [(w,int(s)),(w.translate(str.maketrans('12','21')),3-int(s))]:
        n,path=descend(raw,t,int(g))
        if d:assert path[d][2]==0
        else:assert not n
        counts[int(g),d]+=1
print("residual",counts)
