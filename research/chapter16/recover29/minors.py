"""Recover unshifted readings from the signed scan, then test numeric cuts."""
from hashlib import sha256
from math import log2
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'signed29'))
from jobs import prefixes
from central.central import witness, det
from extra import extra


def lines(path, width):
    rows = [list(map(int, r)) for r in path.read_text().splitlines()]
    assert all(len(row) == width and max(row) <= 2 for row in rows)
    return rows


def restore(raw, offsets, ids):
    shifts = [tuple(map(int, s.split())) for s in offsets.read_text().splitlines()]
    assert [k for k,a,b in shifts] == ids and len(raw) == 3*len(ids)
    for i, r in enumerate(raw):
        _, a, b = shifts[i//3]
        r[-4] = (r[-4]+a)%3
        r[-3:] = [(v+b)%3 for v in r[-3:]]
    return raw


def small(tmp, tables):
    for n in range(6,9):
        ids = list(range(3**(n-3)))
        raw = restore(lines(tmp/f'raw{n}',n+2), tmp/f'offset{n}', ids)
        table = lines(tables/f'table{n}', n)
        assert len(table) == 3*len(raw)
        for i,r in enumerate(raw):
            assert r[:-3] == table[3*i][:-1]
            assert r[-3:] == [t[-1] for t in table[3*i:3*i+3]]
        print('restored',n,len(raw),'triples')


def generators(block, j):
    assert len(block) == 3**(11-j)
    row = [1]+block[0][:j]
    for i in range(j+1,13):
        row.extend(r[i-1] for r in block[::3**(12-i)])
    row.extend(v for r in block for v in r[-3:])
    assert len(row) == 1+j+(3**(13-j)-1)//2
    return row


minors = []
def report(label, rows, size):
    d, ri, ci = witness(rows, size)
    minors.append(''.join(''.join(str(rows[i][j]) for j in ci)+'\n' for i in ri))
    print(label, len(rows), len(rows[0]), 'rank', size, 'det', d)
    for name, total, used in [('row',len(rows),ri),('column',len(rows[0]),ci)]:
        if len(used)*2 < total:
            print(name,'indices',*used)
        elif len(used)<total:
            print(name,'omissions',*sorted(set(range(total))-set(used)))


def main(tmp):
    for filename in ('early13','table13','extra13','offset13','more13'):
        print(filename,sha256((tmp/filename).read_bytes()).hexdigest())
    early = lines(tmp/'early13',9)
    assert len(early) == 3**8
    fourth = []
    for k in range(0,len(early),81):
        block = early[k:k+81]
        row = [1]+block[0][:4]
        for i in range(5,10):
            row.extend(r[i-1] for r in block[::3**(9-i)])
        fourth.append(row)
    report('fourth',fourth,81)
    groups = {}
    for name, xs, filename in [('table13',prefixes(13),'offset13'),('extra13',extra(),'more13')]:
        ids = [81*x+i for x in xs for i in range(81)]
        raw = restore(lines(tmp/name,15), tmp/filename, ids)
        for k,x in enumerate(xs):
            assert x not in groups
            groups[x] = raw[243*k:243*(k+1)]
    for x,group in groups.items():
        for i,r in enumerate(group):
            w = 9*x+i//27
            assert r[:8] == early[w][:8]
            assert r[8] == (early[w][8] - i//9%3)%3
    print('first nine cross-check',len(groups)*243)
    assert set(27*i for i in range(27)) <= set(groups)
    for j in (5,6,7):
        if j == 5:
            rows = [generators(groups[x],6) for x in sorted(groups) if x%3 == 0]
        else:
            step = 3**(11-j)
            rows = [generators(group[k:k+step],j)
                    for x,group in sorted(groups.items()) for k in range(0,243,step)]
        report(f'cut {j}', rows, min(len(rows),len(rows[0])))
    (tmp/'minors.txt').write_text(''.join(minors))
    bounds = [min(3**j,1+j+(3**(13-j)-1)//2) for j in range(1,13)]+[13]
    lower = bounds.copy()
    lower[4:6] = [sum(x%3==0 for x in groups), len(groups)]
    for name,ranks in [('lower',lower),('upper',bounds)]:
        cost = sum(map(log2,ranks))
        print(name,*ranks,'cost',round(cost,6),'fraction',round(cost/(91*log2(3)),6))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    if len(sys.argv)==1:
        saved = Path(__file__).with_name('minors.txt').read_text().splitlines()
        for j,n in enumerate((81,58,130,372),4):
            rows = [list(map(int,r)) for r in saved[:n]]
            assert len(rows)==n and all(len(r)==n and max(r)<=2 for r in rows)
            d = det(rows)
            assert d
            print('cut',j,'size',n,'det',d)
            saved = saved[n:]
        assert not saved
        raise SystemExit
    tmp = Path(sys.argv[1])
    if len(sys.argv)>2:
        small(tmp,Path(sys.argv[2]))
    main(tmp)
