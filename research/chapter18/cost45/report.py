"""Compare candidate residuals to the exhaustive totals, including all zero counts."""
from collections import Counter
from pathlib import Path
def records(name):
    return [list(map(int,r.split())) for r in Path(name+'.txt').read_text().splitlines() if not r.startswith('count')]
def pending(name):
    rows=Counter()
    for line in Path(name+'.txt').read_text().splitlines():
        i,t,k,r,n=line.split()
        rows[int(t[46]),int(k),int(r)]+=int(n)
    return rows
zero=pending('zero')
positive=pending('positive')
for name in ('plus','minus'):
    rows=records(name)
    print(name,'signed',sum(r[-1] for r in rows),'largest K',max(r[1] for r in rows),'last tie',max(r[3] for r in rows))
    parts=Path(name+'-scan.txt').read_text().splitlines()
    for j,label in enumerate(('zero','all')):
        n=next(i for i,s in enumerate(parts) if s.startswith('count'))
        block=[list(map(int,s.split())) for s in parts[:n]]
        total=sum(r[-1] for r in block)
        assert total==int(parts[n].split()[1])
        parts=parts[n+1:]
        fail=Counter({(d,k,h):v for d,k,h,v in block if h<0})
        if name=='minus':
            assert total==31388408*(403 if j else 1)
            assert fail==(zero+Counter({k:v*402 for k,v in positive.items()}) if j else zero)
        else:
            assert not fail and all(0<h<=3**16 for d,k,h,v in block)
        print(label,total,'last hit',max(r[2] for r in block),'pending',sum(fail.values()))
    assert not parts
print('pending by depth, cutoff, status: zero, per positive state')
for k,v in sorted(zero.items()):print(*k,v,positive[k])
assert sum(2**r.split()[-1].count('*') for r in Path('pending.txt').read_text().splitlines())==sum(zero.values())
