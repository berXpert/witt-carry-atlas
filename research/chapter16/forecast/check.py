from collections import Counter
from hashlib import sha256
from itertools import product, groupby, combinations
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from generate import build


def measure(rows, atlas):
    words = list(map(''.join, product('012', repeat=11)))
    with atlas.open() as f:
        orders = [tuple(map(int, line.split())) for line in f]
    assert len(words) == len(rows) == len(orders)
    for row, (d, e, p, q) in zip(rows, orders):
        assert (p != q) == (2*d == e)
        if d > 1:
            assert row[:d-2].strip(b'0') == b''
            if d < len(row)+2:
                assert row[d-2] != 48
    idx = sorted(range(len(rows)), key=rows.__getitem__)
    print('retained lengths', sorted(Counter(map(len, rows)).items()))

    def differs(i, j):
        p,q = orders[i][2:]
        r,s = orders[j][2:]
        return ((p!=q)!=(r!=s), (p>q)-(p<q)!=(r>s)-(r<s), (p,q)!=(r,s), True)

    def report(name, indices):
        best = [0]*4
        example = [None]*4
        for i, j in zip(indices, indices[1:]):
            k = next(t for t,(a,b) in enumerate(zip(rows[i], rows[j]),2) if a != b)
            for l, diff in enumerate(differs(i, j)):
                if diff and k > best[l]:
                    best[l] = k
                    example[l] = words[i], orders[i][2:], words[j], orders[j][2:]
        print(name, len(indices), *best)
        if name in ('all', 'units', 'zeros'):
            for key, pair in zip(('tie','sign','pair','word'),example):
                print(key, *pair)
        if name in ('all', 'zeros'):
            for l, k in enumerate(best):
                counts = Counter()
                for _, group in groupby(indices, key=lambda i: rows[i][:k-2]):
                    for i, j in combinations(group, 2):
                        if differs(i, j)[l]:
                            assert rows[i][k-2] != rows[j][k-2]
                            counts[tuple(sorted((words[i].count('0'), words[j].count('0'))))] += 1
                print('last collisions', k, sorted(counts.items()))
        return best

    all_end = report('all', idx)
    print('observed minus forecast', *(a-b for a,b in zip(all_end,(759,837,837,870))))
    report('units', [i for i in idx if '0' not in words[i]])
    report('zeros', [i for i in idx if '0' in words[i]])
    for z in range(1,11):
        report('exactly-'+str(z), [i for i in idx if words[i].count('0') == z])


if __name__ == '__main__':
    here = Path(__file__).resolve().parent
    digest = sha256((here/'forecast.txt').read_bytes()).hexdigest()
    assert digest == 'e8d02389acb5135d9ec86df14db7bce8000f9d937354868217835efbddc862c9'
    with TemporaryDirectory() as tmp:
        build(here.parent/'ancestry/scan.cpp', Path(tmp))
        rows = subprocess.check_output([str(Path(tmp)/'rows'), '11']).splitlines()
        measure(rows, Path(sys.argv[1]))
