"""Read numeric responses with the final digit set to zero. Project at the central cuts."""
from hashlib import sha256
from itertools import product
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from central.central import pivots, witness
from high.check import read
from suffix27.central import interpolate, rank
from swaps import relations


def extra_prefixes(i):
    """The i-th shard of additional five-digit prefixes at n=12."""
    return range(108+15*i, 123+15*i)


def load(name, n, prefixes, width):
    data = (folder / name).read_bytes()
    print(name, 'sha256', sha256(data).hexdigest())
    raw = read(data)
    verify(raw, n, prefixes, width)
    return raw


def verify(raw, n, prefixes, width):
    assert len(raw) == len(set(raw)) == len(prefixes)*width
    assert all(len(v) == n and max(v) <= 2 for v in raw)
    # Check every observed intercept in each triangular formula.
    for k in range(n-1):
        slope = (-1)**(n-k)
        step = 3**(n-k-2)
        intercepts = {}
        for t, v in enumerate(raw):
            w = (prefixes[t//width]*width + t%width)//step
            c = (v[k] - slope*(w%3))%3
            assert intercepts.setdefault(w//3, c) == c


def strings(v):
    return ''.join(map(str, v))


def project(raw, n, prefixes):
    j = (n-1)//2
    q = n-j-1
    s = 3**q
    a = len(prefixes)
    old = [[1]*a] + [[raw[x*s][k] for x in range(a)] for k in range(j)]
    for i in range(j+1, n+1):
        w = i-j-1
        rows = [interpolate((raw[x*s+y*3**(n-i)][i-1] for y in range(3**w)), w)
                for x in range(a)]
        old.append([r[-1] for r in rows])
    d = rank(old)
    assert d == n+1
    groups = {}
    for e, col in zip(product(range(3), repeat=q), zip(*rows)):
        key = tuple(e.count(i) for i in range(3))
        if key != (0, 0, q):
            groups.setdefault(key, []).append(col)
    balanced = []
    defects = []
    for key, cols in groups.items():
        gain = rank(old+cols)-d
        if gain != min(len(cols), a-d):
            defects.append((key, len(cols), gain))
        if max(key)-min(key) <= 1:
            balanced.extend(cols)
    print('cut', j, 'prefixes', a, 'baseline', d, 'types', len(groups), 'defects', defects)
    assert defects == ([((1, 0, 2), 3, 1)] if n == 6 else [])
    for x, row in zip(prefixes, zip(*(old+balanced))):
        if n != 11 or x < 105 or 162 <= x < 165:
            print(n, x, strings(row[:d]), strings(row[d:]), file=compact)


def comparables(raw, n, offsets):
    """Same five intervening digits, omitting X_6 at n=12 by setting it to zero."""
    start = n-5
    baseline = [[1]*243] + [[raw[t][i] for t in offsets] for i in range(start-1)]
    earlier = baseline[:]
    for i in range(start, n+1):
        q = i-start
        rows = [interpolate((raw[t+y*3**(n-i)][i-1] for y in range(3**q)), q) for t in offsets]
        baseline.append([row[-1] for row in rows])
        if i < n:
            earlier.extend(zip(*rows))
    earlier.append(baseline[-1])
    family = [c for e, c in zip(product(range(3), repeat=5), zip(*rows))
              if sorted(e.count(k) for k in range(3)) == [1, 2, 2]]
    assert len(family) == 90
    r = len(list(pivots(zip(*earlier))))
    print('five suffix digits', n, 'earlier and last square', r, 'gain',
          len(list(pivots(zip(*(earlier+family)))))-r)
    return baseline, family


def cuts(raw, n, prefixes):
    # Complete 6-digit prefixes. Each has all intervening digits and X_n=0.
    s = 3**(n-7)
    six = [3*x+t for x in prefixes for t in range(3)]
    if n == 12:
        more = [x for i in range(9) for x in extra_prefixes(i)]
        raw += load('extra12', n, [3*x for x in more], s)
        six.extend(3*x for x in more)
        verify(raw, n, six, s)
    right = [[1, *raw[x*s][:6]] +
             [raw[x*s+y*3**(n-i)][i-1] for i in range(7, n+1) for y in range(3**(i-7))]
             for x in range(len(six))]
    b = 7+(3**(n-6)-1)//2
    assert len(right[0]) == b
    d, ri, _ = witness(right, b)
    print('right 6', len(six), 'rank', b, 'det', d, 'rows', *(six[x] for x in ri))

    # At length 12 take X_6 zero. At length 11 take every X_6.
    starts = [t*s for t, x in enumerate(six) if x%3 == 0]
    assert [x//3 for x in six if x%3 == 0] == list(range(243))
    last = [[1]+[raw[t+y][-1] for y in range(243)] for t in starts]
    rows = [row+[raw[t+3*y][-2] for y in range(81)] for row, t in zip(last, starts)]
    r = len(list(pivots(last)))
    assert r == 242
    z, = relations(last)
    first = sum(c*row[244] for c, row in zip(z, rows))%3
    assert first
    print('scalar row relation', strings(z), 'first penultimate value', first)
    d, _, ci = witness(rows, 243)
    print('left 5 last', r, 'last two 243 det', d, 'cols', *ci)
    if n == 12:
        side = load('side12', n, [81*x+27 for x in more], 9)
        blocks = [27*x+y for x in six for y in range(27)] + [81*x+27 for x in more]
        verify(raw+side, n, blocks, 9)
        extra = [raw[t+243:t+252] for t in starts[:108]]
        extra.extend(side[t:t+9] for t in range(0, len(side), 9))
        extended = [row+[v[-1] for v in block] for row, block in zip(last, extra)]
        print('scalar supplement values',
              *(sum(c*row[i] for c, row in zip(z, extended))%3 for i in range(244, 253)))
        d, _, ci = witness(extended, 243)
        print('left 5 last extended 243 det', d, 'cols', *ci)
    return comparables(raw, n, starts)


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit('Use Python with assertions and supply a table directory')
    folder = Path(sys.argv[1])
    joint, both = [], []
    with (folder/'balanced.txt').open('w') as compact:
        for n in range(5, 13):
            j = (n-1)//2
            prefixes = list(range(108 if n == 12 else 3**j))
            raw = load('table'+str(n), n, prefixes, 3**(n-1-j))
            project(raw, n, prefixes)
            if n >= 11:
                base, family = cuts(raw, n, prefixes)
                joint.extend(base)
                both.extend(family)
    print('joint baselines', rank(joint), 'combined gain', rank(joint+both)-rank(joint))
