"""Which tie-edge combinations survive additional coefficient readings?"""
from pathlib import Path
from runpy import run_path

ties = run_path(str(Path(__file__).resolve().parents[1] / 'ties' / 'check.py'))
order = ties['order']


class Span:
    """F3 column elimination with disjoint bitsets for residues 1 and 2."""
    def __init__(self):
        self.pivots = {}

    def add(self, a, b=0):
        while a | b:
            i = (a | b).bit_length()-1
            if i not in self.pivots:
                self.pivots[i] = (a, b) if a >> i else (b, a)
                return
            x, y = self.pivots[i]
            if a >> i:
                x, y = y, x
            c, z = ~(a | b), ~(x | y)
            a, b = (a & z) | (x & c) | (b & y), (b & z) | (y & c) | (a & x)

    def __len__(self):
        return len(self.pivots)


def profile(rows, indicators=True):
    joint, augmented = Span(), Span()
    columns = {}
    for i, (edge, _) in enumerate(rows):
        for label in [edge, ('+', edge[0]), ('-', edge[1])]:
            columns[label] = columns.get(label, 0) | (1 << i)
    for label, bits in columns.items():
        if isinstance(label[0], int):
            joint.add(bits)
        else:
            augmented.add(bits)
    history = [(-1, len(joint)-len(augmented))]
    for k in range(len(rows[0][1][0])):
        for sign in (0, 1):
            a, b = [sum(1 << i for i, (_, f) in enumerate(rows) if f[sign][k] == c)
                    for c in (1, 2)]
            for basis in (joint, augmented):
                if indicators:
                    basis.add(a)
                    basis.add(b)
                else:
                    basis.add(a, b)
        deficit = len(joint)-len(augmented)
        if deficit != history[-1][1]:
            history.append((k, deficit))
        if deficit == 0:
            break
    return history


def run(n):
    rows = []
    first = {}
    for w, A, B, P, M in ties['samples'](n, cap=314 if n == 7 else 160):
        edge = order(P), order(M)
        if edge[0] != edge[1]:
            rows.append((edge, (P, M)))
            first.setdefault(edge, (P, M))
    expected = {5: (86, 40, 1, 18, 19, 20),
                6: (194, 54, 3, 26, 38, 83),
                7: (714, 134, 23, 56, 164, 313)}
    words, pairs, deficit, canonical, hot, numeric = expected[n]
    assert (len(rows), len(first)) == (words, pairs)
    for group, limits in [(list(first.items()), (canonical, canonical)),
                          (rows, (hot, numeric))]:
        for indicator, last in zip((True, False), limits):
            history = profile(group, indicator)
            print(n, len(group), 'indicator' if indicator else 'numeric', history)
            assert history[0] == (-1, deficit) and history[-1] == (last, 0)
            if n == 7 and group is rows:
                assert history[1][0] == (158 if indicator else 301)


if __name__ == '__main__':
    for n in (5, 6, 7):
        run(n)
