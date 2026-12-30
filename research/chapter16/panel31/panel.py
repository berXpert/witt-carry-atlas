"""Expand the Cycle 29 balanced test to all 630 columns at fourteen."""
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from itertools import product
from pathlib import Path
import subprocess
import sys

D = Path('research/chapter16/signed29')
sys.path.insert(0,str(D))
from project import interpolate, signed, rank, strings, types


def groups():
    out = defaultdict(list)
    for e in product(range(3),repeat=7):
        key = tuple(e.count(i) for i in range(3))
        if sorted(key)==[2,2,3]:
            out[key].append(e)
    return out


def scan(x,exe,tmp):
    start = x*2187
    with (tmp/f'p{x}').open('w') as out, (tmp/f'log{x}').open('w') as log:
        subprocess.run([exe,'14','2',str(start),str(start+2187)],stdout=out,stderr=log,check=True)
    print('finished prefix',x,flush=True)


def extract(tmp,n):
    labels = sum(groups().values(),[])
    old = sum(types(14).values(),[])
    old_rows = {int(i):r for t,i,b,r in (s.split() for s in (D/'columns.txt').read_text().splitlines()) if t=='14'}
    with (tmp/'panel.txt').open('w') as out:
        for x in range(n):
            raw = (tmp/f'p{x}').read_bytes()
            rows = raw.decode('ascii').splitlines()
            assert len(rows)==729 and all(len(r)==3 and set(r)<=set('012') for r in rows)
            values = interpolate(map(int,''.join(rows)),7)
            cols = {e:values[int(strings(e),3)] for e in labels}
            if x in old_rows:
                assert strings(cols[e] for e in old)==old_rows[x]
            print(x,sha256(raw).hexdigest(),strings(cols.values()),file=out)


def check(path):
    data = [s.split() for s in path.read_text().splitlines()]
    n = len(data)
    assert n==13
    assert [int(i) for i,h,r in data]==list(range(n))
    assert all(len(h)==64 and len(r)==630 and set(r)<=set('012') for i,h,r in data)
    labels = sum(groups().values(),[])
    rows = [tuple(map(int,r)) for i,h,r in data]
    cols = dict(zip(labels,zip(*rows),strict=True))
    s = dict(zip(labels,zip(*(signed(labels,r) for r in rows)),strict=True))
    def gain(columns):
        return rank([[1]*n]+list(columns))-1
    assert gain(cols.values())==gain(s.values())
    print('rows',n,'columns',len(cols),'gain over constant',gain(cols.values()))
    for key,es in groups().items():
        layers = defaultdict(list)
        for e in es:
            layers[sum(a>b for a,b in zip(e[::2],e[1::2]))].append(s[e])
        print(key,len(es),'gain',gain(cols[e] for e in es),'signed layers (minus, count, gain)',
              [(k,len(v),gain(v)) for k,v in sorted(layers.items())])
    # Each fixed pair of zero positions gives a slice analogous to Cycle 29.
    slices = Counter()
    for i in range(7):
        for j in range(i):
            part = [v for e,v in cols.items() if e[i]==e[j]==0]
            assert len(part)==50
            slices[gain(part)] += 1
    print('gains for two fixed zero positions', sorted(slices.items()))
    pairs = Counter()
    collisions = []
    for i,e in enumerate(labels):
        for f in labels[:i]:
            r = gain([cols[e],cols[f]])
            pairs[r] += 1
            if r<2:
                collisions.append((strings(f),strings(e)))
    print('two-column gains', sorted(pairs.items()))
    print('first dependent pairs on sample',collisions[:5])
    print('constant columns',sum(gain([c])==0 for c in cols.values()))


if __name__=='__main__':
    if not __debug__ or len(sys.argv) not in (1,3,5):
        raise SystemExit('Usage: panel.py [TMP ROWS [SCANNER WORKERS]]')
    if len(sys.argv)==1:
        check(Path(__file__).with_name('panel.txt'))
    else:
        tmp,n = Path(sys.argv[1]),int(sys.argv[2])
        assert n==13
        if len(sys.argv)==5:
            with ThreadPoolExecutor(max_workers=int(sys.argv[4])) as pool:
                list(pool.map(lambda x:scan(x,sys.argv[3],tmp),range(n)))
        extract(tmp,n)
        check(tmp/'panel.txt')
