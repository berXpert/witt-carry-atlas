from forms import descend
from pathlib import Path
from collections import Counter

def cases(path):
    counts=Counter()
    for line in Path(path).read_text().splitlines()[:-5]:
        w,s,g,d=line.split()
        d=int(d)
        assert w.startswith('1') and d in (0,1,3)
        for raw,t in [(w,int(s)),(w.translate(str.maketrans('12','21')),3-int(s))]:
            yield raw,t,int(g),d

counts=Counter()
for w,s,g,d in cases('../cost30/descent.txt'):
    ext=w+str(s*g%3)+str(s)
    n,path=descend(ext,3-s,1)
    assert path!='opposite' and n==1
    counts[g,n]+=1
print('previous',counts)
counts=Counter()
for w,s,g,d in cases('descent.txt'):
    assert len(w)==35
    n,path=descend(w,s,g)
    if d:assert path[d][2]==0
    else:assert not n
    counts[g,d]+=1
print('residual',counts)
for line in Path('descent.txt').read_text().splitlines()[-4:]:
    c=list(map(int,line.split()[1:]))
    print(sum(c),c[1],sum(c[2:]),c[0])
