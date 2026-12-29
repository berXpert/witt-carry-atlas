"""Refine by actual contact answers without taking the signed ratio as a label."""
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[2] / 'chapter18/contact-class'
sys.path[:0] = [str(root / ('k'+str(i))) for i in (13, 12, 11, 10, 9, 8, 7, 5)]
import contact27, contact25, contact23, contact, decoder
sys.path.extend([str(root / 'k3'), str(root.parent / 'blocks')])
from sparse import slots, rows, depth, words

if not __debug__:
    raise RuntimeError('enable assertions')


def dictionaries(key):
    for layer in (contact27.table()['states'], contact25.table()['states'],
                  contact23.table()['smallStates'], contact.table()['states'],
                  decoder.table()['states']):
        key, hits = layer[key]
        yield hits


def answer(key, t):
    v = contact27.decode(key, t)
    if v == 'nontie':
        return v
    assert isinstance(v, tuple) and v[1] in (1, 2) and 378*v[2] == 9+v[0]
    return v[:2]


def refine(groups, signature):
    out = []
    for group in groups:
        buckets = defaultdict(list)
        for key in group:
            buckets[signature(key)].append(key)
        out.extend(buckets.values())
    return out


def report(n, groups):
    sizes = [len({k[:6] for k in g}) for g in groups]
    print('units, classes, classes crossing ratios', 9+2*n, len(groups),
          sum(v > 1 for v in sizes))


def eleven():
    # K8 negative() measures offsets at scale 3^10. Rescale to the 11-unit M.
    lookup = {}
    counts = Counter()
    for w in words(11):
        A, B = slots(w[:9])
        x = A[0]
        r = [(-B[0]) % 3]
        for i in range(1, 5):
            r.append((x**i*B[i]-sum(x**(j+1)*A[j]*r[i-j] for j in range(1, i+1))) % 3)
        ratio = ''.join(map(str, [x]+r))
        t = w[9:]
        got = contact.negative(contact27.table()['series'][ratio], t)
        A, B = slots(w)
        if B[0]:
            c = rows(A, B)[0]
            i = depth(c)
            assert i is not None and got == (-3**(10-i), c[i])
            expected = (-3**(5-i), c[i])
            counts[str(i)] += 1
        else:
            assert got == 'nontie'
            expected = 'nontie'
            counts['nontie'] += 1
        assert lookup.setdefault((ratio, t), expected) == expected
    assert len(lookup) == 118*4
    print('11-unit depth counts', sorted(counts.items()))


def main():
    states = contact27.table()['states']
    assert set(states) == set(contact27.table()['keys'].values())
    assert len(states) == 291
    ratios = Counter(k[:6] for k in states)
    assert len(ratios) == 118 and max(ratios.values()) == 12
    print('one pair', sorted(Counter(contact27.decode(k, t) for k in states
                                     for t in ('11', '12', '21', '22')).items()))
    eleven()
    groups = [list(states)]
    for n in (2, 3, 4):
        words = [''.join(t) for t in product('12', repeat=2*n)]
        groups = refine(groups, lambda k: tuple(answer(k, t) for t in words))
        report(n, groups)
    # Now every surviving group has a single signed ratio. Negative hits
    # and nonties coincide. Only silent suffixes can separate its members.
    assert all(len({k[:6] for k in g}) == 1 for g in groups)
    tables = {k: list(dictionaries(k))[::-1] for k in states}
    for n in range(5, 10):
        new = []
        for g in groups:
            if len(g) == 1:
                new.append(g)
                continue
            words = sorted(tables[g[0]][n-5])
            assert all(sorted(tables[k][n-5]) == words for k in g)
            assert all(len(t) == 2*n for t in words)
            new.extend(refine([g], lambda k: tuple(answer(k, t) for t in words)))
        groups = new
        report(n, groups)
    assert len(groups) == 291


if __name__ == '__main__':
    main()
