"""RR14. Invert all RR13 line sums and compare structural survivors with witnesses."""
from collections import Counter
from itertools import combinations_with_replacement, product
from pathlib import Path

if not __debug__:
    raise RuntimeError("enable assertions")

here = Path(__file__).resolve().parent
dirs = [v for v in product(range(3),repeat=3) if next(filter(bool,v),0)==1]
names = [''.join(map(str,v)) for v in dirs]
baseline = [int(line.split()[2]) for line in
            (here.parent/'rr12/bounds/expected.txt').read_text().splitlines()
            if line[:3] in names]
baseline[names.index('100')] = 6  # RR13 separate bound
assert len(baseline)==13 and sum(baseline)==120


def dot(t,v):
    return sum(a*b for a,b in zip(t,v))%3


def witness_types():
    rows = (here/'rows.txt').read_text().splitlines()
    assert len(rows)==9
    result = {}
    for j in range(0,len(rows),3):
        tests = [{p:int(w) for p,w in (token.split(':') for token in row.split())}
                 for row in rows[j:j+3]]
        grid = [p for p in set().union(*tests) if p[1]!='0']
        assert len(grid)==14
        columns = [tuple(test.get(p,0) for test in tests) for p in grid]
        counts = Counter(tuple(next(filter(bool,v))*a%3 for a in v) for v in columns)
        result[tuple(counts[t] for t in dirs)] = j//3+1
    assert len(result)==3
    return result


def classify():
    witnesses = witness_types()
    lines = [[i for i,v in enumerate(dirs) if not dot(t,v)] for t in dirs]
    print('id excess decision',*names)
    n = 0
    for slots in combinations_with_replacement(range(13),6):
        excess = Counter(slots)
        sizes = [b+excess[i] for i,b in enumerate(baseline)]
        totals = [sum(sizes[i] for i in line) for line in lines]
        if any(s%3 or s>42 for s in totals):
            continue
        n += 1
        m = tuple(14-s//3 for s in totals)
        assert sum(m)==14 and max(m)<=4
        assert sizes==[14-sum(m[i] for i in line) for line in lines]
        if sizes[names.index('100')]!=6:
            reason = 'A-size'
        elif any(count%2 for v,count in zip(dirs,m) if not v[0]):
            reason = 'odd-pair'
        elif any(count>2 for v,count in zip(dirs,m) if v[0]):
            reason = 'repeat-triple'
        else:
            reason = 'witness-'+str(witnesses.pop(m))
        label = ','.join(f'{names[i]}+{k}' for i,k in excess.items())
        print(f'{n:02}',label,reason,*m)
    assert n==31 and not witnesses


if __name__=='__main__':
    classify()
