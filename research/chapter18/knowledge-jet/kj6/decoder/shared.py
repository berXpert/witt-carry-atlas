"""Verify one sparse four-trit decoder for both KJ5 settings."""
from collections import defaultdict
from itertools import combinations
import sys

# Run from kj5/decoder to use the same parent reconstruction and normal form.
sys.path.insert(0, '.')
from lookup import canonical, read


ROWS = ((115, 116, 120, 122), (81, -108, 119), (72, 112, 114), (99, 111, 117))


def encode(word):
    """Signed offsets, zero extension and arithmetic modulo three."""
    return ''.join(str(sum((1 if i > 0 else -1) * word[abs(i)]
                           for i in row if abs(i) < len(word)) % 3)
                   for row in ROWS)


def check(groups, length, width, decoder):
    supports = set()
    counts = []
    for key, entries in sorted(groups.items()):
        labels = {p for _, _, p in entries}
        if len(labels) == 1:
            assert decoder[key].setdefault('-', next(iter(labels))) in labels
            continue
        words = {}
        for e, t, p in {(e[:length], t[:width], p) for e, t, p in entries}:
            w = canonical(key[2], e, t)
            assert words.setdefault(w, p) == p
            # Deliberately omit the setting from the decoder key.
            assert decoder[key].setdefault(encode(w), p) == p
        counts.append(len(words))
        for (a, p), (b, q) in combinations(words.items(), 2):
            if p != q:
                assert len(a) == len(b)
                supports.add(frozenset(i for i in range(len(a)) if a[i] != b[i]))
    minimal = [s for s in supports if not any(t < s for t in supports)]
    used = [abs(i) for row in ROWS for i in row if abs(i) < width]
    assert len(set().union(*minimal)) == sum(map(len, minimal))
    assert all(s.intersection(used) for s in minimal)
    assert len(used) == len(minimal) == {120: 11, 123: 13}[width]
    largest = max(sum(abs(i) < width for i in row) for row in ROWS)
    assert largest == (len(used) + 3) // 4
    print(length, width, 'nonconstant keys', len(counts), 'words by key', sum(counts))
    print('disjoint supports', sorted(sorted(s) for s in minimal))
    print('entries', len(used), 'largest row', largest)


if __name__ == '__main__':
    with open(sys.argv[1], 'rb') as source:
        groups = read(source)
    decoder = defaultdict(dict)
    for pair in [(6, 120), (4, 123)]:
        check(groups, *pair, decoder)
    print('keys', len(decoder), 'combined entries', sum(map(len, decoder.values())))
    print('x s k head | depth,trit pairs | codes')
    for key, table in sorted(decoder.items()):
        for label in sorted(set(table.values())):
            codes = sorted(c for c, p in table.items() if p == label)
            print(*key, '|', *label, '|', *codes)
