"""Check the 55 control, new six-slot gate totals and partition counts."""
from pathlib import Path
from sys import argv
for name in argv[1:]:
    path=Path(name)
    n=int(path.name)
    parts=[(path/f'stats{i}').read_text().splitlines() for i in range(8)]
    assert all(len(a)==7 for a in parts)
    lines=[]
    for block in zip(*parts):
        label,*cols=zip(*(s.split() for s in block))
        assert len(set(label))==1
        lines.append(label[0]+' '+' '.join(str(sum(map(int,col))) for col in cols))
    if n==20:
        assert lines==(Path('../cost35/counts.txt').read_text()+Path('../cost35/depth.txt').read_text()).splitlines()
    else:
        gate=Path('../cost37/gates.txt').read_text().splitlines()[-5:]
        assert lines[0]==gate[0][9:]+' 0'
        for a,b in zip(lines[1:4],gate[1:4]):
            c=list(map(int,a.split()[1:]))
            assert [sum(c),c[1],sum(c)-c[1]]==list(map(int,b.split()))
        assert set(lines[4].split()[1:])=={'0'}
    rows=sum(sum(1 for line in (path/f'part{i}').open('rb')) for i in range(8))
    assert 2*rows==sum(int(s.split()[1]) for s in lines[1:4])
    print('pairs',n,'representatives',rows)
    print(*lines,sep='\n')
