from pathlib import Path
from collections import Counter
import sys
path=Path(sys.argv[1])
gate=Path('../cost44/gates.txt').read_text().splitlines()[-5:]
parts=[(path/f'stats{i}').read_text().splitlines() for i in range(8)]
assert all(len(a)==7 for a in parts)
lines=[]
for block in zip(*parts):
    label,*cols=zip(*(s.split() for s in block))
    assert len(set(label))==1
    lines.append(label[0]+' '+' '.join(str(sum(map(int,col))) for col in cols))
assert lines[0]==gate[0][9:]+' 0'
for a,b in zip(lines[1:4],gate[1:4]):
    c=list(map(int,a.split()[1:]))
    assert [sum(c),c[1],sum(c)-c[1]]==list(map(int,b.split()))
assert set(lines[4].split()[1:])=={'0'}
print(*lines,sep='\n')
hist=Counter()
for i in range(8):
    for line in (path/f'part{i}').open():
        w,s,g,d=line.split()
        assert len(w)==45 and int(d)>=0
        hist[int(d),w.count('*')]+=1
rows=sum(n<<k for (d,k),n in hist.items())
assert 2*rows==sum(int(s.split()[1]) for s in lines[1:4])
print('compressed',sum(hist.values()),'unsigned',rows)
for d in sorted({d for d,k in hist}):
    print('depth',d,'signed',sum(n<<(k+1) for (j,k),n in hist.items() if j==d),'by stars',*[hist[d,k] for k in range(16)])
