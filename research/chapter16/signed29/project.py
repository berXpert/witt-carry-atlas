"""Project selected scalar readings to balanced and signed pair columns over F3."""
from collections import defaultdict
from hashlib import sha256
from itertools import product
from pathlib import Path
import sys

from jobs import prefixes
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from central.central import witness
from suffix27.central import interpolate, rank


def types(n):
    ans = defaultdict(list)
    for e in product(range(3), repeat=n-7):
        counts = tuple(e.count(i) for i in range(3))
        if max(counts)-min(counts) <= 1 and (n == 13 or e[:2] == (0, 0)):
            ans[counts].append(e)
    return ans


def signed(labels, row):
    lookup = dict(zip(labels, row))
    for e in labels:
        terms = {e: 1}
        orientation = 1
        for k in range(0, len(e)-1, 2):
            a, b = e[k:k+2]
            if a == b:
                continue
            sign = 1 if a < b else -1
            orientation *= sign
            terms.update({u[:k]+(b, a)+u[k+2:]: sign*c for u, c in terms.items()})
        # Descending labels index the ascending string minus its swap.
        yield orientation*sum(c*lookup[t] for t, c in terms.items())%3


def strings(seq):
    return ''.join(map(str, seq))


def extract(table, path):
    with path.open('w') as output:
        for n in (13, 14):
            data = (table/f'table{n}').read_bytes()
            print(n, 'sha256', sha256(data).hexdigest())
            rows = [list(map(int, r)) for r in data.decode('ascii').splitlines()]
            labels = sum(types(n).values(), [])
            q = 6 if n == 13 else 5
            size = 3**(q-1)
            assert len(rows) == size*len(prefixes(n))
            assert all(len(r) == (15 if n == 13 else 3) and max(r) <= 2 for r in rows)
            intercepts = [{} for _ in range(11)]
            for t, x in enumerate(prefixes(n)):
                group = rows[t*size:(t+1)*size]
                last = interpolate((v for r in group for v in r[-3:]), q)
                base = [1]
                if n == 13:
                    for u, r in enumerate(group):
                        for k in range(11):
                            w = (x*size+u)//3**(10-k)
                            c = (r[k]-(-1)**(n-k)*(w%3))%3
                            assert intercepts[k].setdefault(w//3, c) == c
                    base.extend(group[0][:6])
                    for i in range(7, 13):
                        width = i-7
                        values = (group[y*3**(5-width)][i-1] for y in range(3**width))
                        base.append(interpolate(values, width)[-1])
                    base.append(last[-1])
                values = [last[int(strings(e), 3)] for e in labels]
                print(n, x, strings(base), strings(values), file=output)


def inspect(n, rows):
    groups = types(n)
    labels = sum(groups.values(), [])
    base = [list(r) for r in zip(*(r[0] for r in rows))]
    columns = [list(r) for r in zip(*(r[1] for r in rows))]
    d = rank(base)
    assert d == (14 if n == 13 else 1)
    print(n, 'baseline', d, 'union', rank(base+columns)-d, 'of', len(columns))
    ordinary = dict(zip(labels, columns))
    transformed = list(zip(*(signed(labels, row[1]) for row in rows)))
    assert rank(base+columns) == rank(base+transformed)
    changed = dict(zip(labels, transformed))
    for key, es in groups.items():
        r = rank(base+[ordinary[e] for e in es])-d
        print('type', key, 'size', len(es), 'gain', r)
        layers = defaultdict(list)
        for e in es:
            count = sum(a > b for a, b in zip(e[::2], e[1::2]))
            layers[count].append(changed[e])
        print('signed layers, minus count size gain',
              [(k, len(cols), rank(base+cols)-d) for k, cols in sorted(layers.items())])
    if n == 13:
        for name, family in [('ordinary', columns), ('signed', transformed)]:
            det, select, _ = witness(list(zip(*(base+family))), 104)
            print(name, 'det', det, 'omit',
                  *(x for k, x in enumerate(prefixes(n)) if k not in select))


def check(path):
    rows = defaultdict(dict)
    for line in path.read_text().splitlines():
        n, x, base, cols = line.split()
        n, x = int(n), int(x)
        assert x not in rows[n] and set(base+cols) <= set('012')
        assert len(base) == (14 if n == 13 else 1)
        assert len(cols) == (90 if n == 13 else 50)
        rows[n][x] = list(map(int, base)), list(map(int, cols))
    assert set(rows) == {13, 14}
    for n in (13, 14):
        assert list(rows[n]) == prefixes(n)
        inspect(n, list(rows[n].values()))


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) > 2:
        raise SystemExit('Supply an optional table directory and enable assertions')
    if len(sys.argv) == 2:
        folder = Path(sys.argv[1])
        extract(folder, folder/'columns.txt')
    else:
        check(Path(__file__).with_name('columns.txt'))
