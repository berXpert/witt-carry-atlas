"""Exact trit frequencies for all directions of the three published maps."""
from itertools import product
from pathlib import Path
import sys
import numpy as np

root = Path(__file__).resolve().parents[2] / 'chapter18/duality'
sys.path.insert(0, str(root / 'orbit9'))
from inputs import row, q256
from rows import silent

if not __debug__:
    raise RuntimeError('enable assertions')


def balance(U):
    # U[z-14, w, d] is the centered output of direction d for suffix w.
    passed = np.zeros((4, 121), dtype=bool)
    for w in range(4):
        v = U[:, w]
        for drop in ([252], [255], [252, 255]):
            indices = np.array(drop)-14
            same = (v[indices] == v[indices-1]).all(axis=0)
            completed = np.delete(v, indices, axis=0)
            if len(drop) == 2:
                completed = np.vstack((completed, -completed.sum(0) % 3))
            counts = (completed[:, :, None] == np.arange(3)).sum(axis=0)
            passed[w] |= same & (counts == 81).all(axis=1)
    print('by suffix', passed.sum(1).tolist(),
          'by number of suffixes', np.bincount(passed.sum(0), minlength=5).tolist())
    assert not passed.all(axis=0).any()


def main(path):
    lines = Path(path).read_text().splitlines()
    words = silent(13)
    assert len(lines) == 3873 and lines[-1] == 'fixed 967'
    for i, line in enumerate(lines[:1032]):
        z, w, a, b = line.split()
        assert (int(z), w) == (i//4, words[i%4]) and len(a) == len(b) == 972
    E = np.array([row(l)[:1305] for l in lines[56:1032]], dtype=int).reshape(244, 4, 1305)
    assert [(j, i) for i in range(14, 258) for j in range(14, i)
            if q256(i) == q256(j)] == [(251, 252), (254, 255)]
    P = np.array([v for v in product(range(3), repeat=5)
                  if next((x for x in v if x), 0) == 1])
    assert P.shape == (121, 5)
    for name in ('orbit12/weights.txt', 'orbit13/gram.txt', 'orbit13/relaxed.txt'):
        weights = np.loadtxt(root / name, dtype=int)
        assert weights.shape == (1305,) and not weights[::3].any()
        F = weights[:, None] // 3**np.arange(5) % 3
        D = (E-E[-1]) @ F % 3
        assert all(len(set(v)) == 220 for v in (D[37-14:] @ 3**np.arange(5)).T)
        print(name)
        balance(D @ P.T % 3)


if __name__ == '__main__':
    main(sys.argv[1])
