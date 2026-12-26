"""The length-twelve holdout. Use python3 check.py /tmp/atlas12."""
from collections import Counter
from itertools import groupby
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

N = 3**12
names = ('tie', 'floor', 'gap', 'sign', 'ordered', 'word')


def word(i):
    return ''.join(str(i//3**j % 3) for j in reversed(range(12)))


def labels(pair):
    p, q = pair
    return p != q, min(p,q), abs(p-q), (p>q)-(p<q), pair


def first(a, b):
    # Rows begin at degree 2. Count common bytes by the top nonzero bit.
    n = min(len(a),len(b))
    delta = int.from_bytes(a[:n], 'big') ^ int.from_bytes(b[:n], 'big')
    assert delta
    return 2+n-(delta.bit_length()+7)//8


def endpoint(rows, indices, orders):
    best = [0]*6
    witnesses = [None]*6
    for i, j in zip(indices, indices[1:]):
        k = first(rows[i], rows[j])
        a, b = labels(orders[i]), labels(orders[j])
        for l in range(6):
            if k > best[l] and (l == 5 or a[l] != b[l]):
                best[l] = k
                witnesses[l] = i,j
    print('population', len(indices), *best)
    for name, pair in zip(names,witnesses):
        if pair:
            i,j = pair
            k = next(t for t,(x,y) in enumerate(zip(rows[i],rows[j]),2) if x != y)
            assert k == best[names.index(name)]
            print(name,k,word(i),orders[i],word(j),orders[j])
    return best


def report(rows, indices, orders, k):
    spectrum = Counter()
    mixed = Counter()
    for _, g in groupby(indices, key=lambda i: rows[i][:k-1]):
        group = list(g)
        size = len(group)
        if size < 2:
            continue
        props = list(zip(*(labels(orders[i]) for i in group)))
        assert len(set(props[0])) == 1
        if props[0][0]:
            spectrum[size] += 1
            for name, values in zip(names, props):
                if len(set(values)) > 1:
                    mixed[name] += 1
        else:
            mixed['off groups'] += 1
            mixed['off words'] += size
    print(k, sum(spectrum.values()), sum(n*c for n,c in spectrum.items()),
          *(mixed[x] for x in ('floor','gap','sign','ordered','off groups','off words')),
          sorted(spectrum.items()))


def run(rows, atlas):
    orders = []
    with atlas.open() as f:
        for row, line in zip(rows, f, strict=True):
            d,e,p,q = map(int,line.split())
            assert (p != q) == (2*d == e)
            if d > 1:
                assert not row[:d-2].strip(b'0')
                if d < len(row)+2:
                    assert row[d-2] != 48
            orders.append((p,q))
    assert len(orders) == N
    print('stored lengths', sorted(Counter(map(len,rows)).items()))
    indices = sorted(range(N),key=rows.__getitem__)
    print(*names)
    all_best = endpoint(rows,indices,orders)
    tie_best = endpoint(rows,[i for i in indices if orders[i][0]!=orders[i][1]],orders)
    print('K, tie groups, tie words, mixed floor/gap/sign/ordered, off groups/words, size counts')
    for k in sorted(set(all_best + tie_best + [tie_best[-1]-1,all_best[-1]-1])):
        if k >= all_best[0]:
            report(rows,indices,orders,k)


if __name__ == '__main__':
    chapter = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(chapter/'forecast'))
    from generate import build
    with TemporaryDirectory() as tmp:
        build(chapter/'ancestry/scan.cpp',Path(tmp))
        rows = subprocess.check_output([str(Path(tmp)/'rows'),'12']).splitlines()
        run(rows,Path(sys.argv[1]))
