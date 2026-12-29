"""D12. Verify the fixed code, simultaneous moments and frozen-tail obstruction."""
from collections import defaultdict
from itertools import product
from multiprocessing import Pool
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'orbit9'))
from inputs import np, q12, q256, row
from rows import silent


def verify(E):
    weights = np.loadtxt(Path(__file__).with_name('weights.txt'), dtype=int)
    assert weights.shape == (1305,) and np.all((0 <= weights) & (weights < 729))
    L = weights[:, None] // 3**np.arange(6) % 3
    assert not L[::3].any()
    print('positions first five, flag, union', np.count_nonzero(weights % 243),
          np.count_nonzero(weights // 243), np.count_nonzero(weights))
    values = E @ L % 3
    powers = 3**np.arange(5)
    codes = values[:, :, :5] @ powers
    groups = defaultdict(set)
    decoded = {}
    assert np.all(E[257:] == E[257])
    for z in range(968):
        for w in range(4):
            key = w, q12(z), codes[z, w]
            groups[key].add(q256(z))
            full = key + (bool(values[z, w, 5]),)
            assert decoded.setdefault(full, q256(z)) == q256(z)
    assert max(map(len, groups.values())) == 2
    print('five-trit keys', len(groups), 'ambiguous', sum(len(g)>1 for g in groups.values()),
          'refined keys', len(decoded))
    assert len(set((k[0], v) for k, v in decoded.items())) == 1024

    # Remove the repeated row at 255 for D11 pattern (1,1,1,1).
    assert np.array_equal(codes[254], codes[255])
    assert np.all(codes[251] != codes[252])
    X = (E[:258] - E[257]) % 3
    Y = np.delete(X[14:], 255-14, axis=0)
    C = (Y @ L[:, :5] % 3).transpose(1, 0, 2)
    assert not (C.sum(1) % 3).any()
    assert not (C.transpose(0, 2, 1) @ C % 3).any()
    monomials = np.array([v for v in product(range(3), repeat=5) if sum(v)==3])
    cubic = (C[:, :, None, :] ** monomials).prod(3).sum(1) % 3
    print('completed images', [len(set(v)) for v in C @ powers],
          'nonzero cubic moments', np.count_nonzero(cubic, axis=1).tolist())
    assert cubic.any(axis=1).all()
    for w in range(4):
        assert len(set(codes[37:258, w])) == 220
    # At each step later rows use no earlier column. New columns
    # have full column rank across the four suffixes.
    end = 1305
    for z in range(256, 35, -1):
        start = np.flatnonzero(X[z].any(axis=0))[0]
        block = X[z, :, start:end]
        block = block[:, block.any(axis=0)]
        # Count all varying columns in this interval, including
        # any first used by earlier rows.
        assert block.shape[1] == X[14:, :, start:end].any(axis=(0,1)).sum()
        assert 1 <= block.shape[1] <= 2
        assert len(set(map(tuple, (np.array(list(product(range(3), repeat=block.shape[1])))
                                    @ block.T % 3)))) == 3**block.shape[1]
        end = start
    assert block.shape == (4, 1)
    changes = np.array(list(product(range(3), repeat=5)))
    trial = (values[36, :, :5] + block[:, 0, None]*changes[:, None, :]) % 3 @ powers
    choices = np.ones(243, dtype=bool)
    counts = []
    for w in range(4):
        choices &= ~np.isin(trial[:, w], codes[37:258, w])
        counts.append(int(choices.sum()))
    print('z=36 candidates after each suffix', counts)
    assert counts[-1] == 0


if __name__ == '__main__':
    lines = Path(sys.argv[1]).read_text().splitlines()
    assert lines.pop() == 'fixed 967' and len(lines) == 3872
    words = silent(13)
    assert len(words) == 4
    for i, line in enumerate(lines):
        z, w, a, b = line.split()
        assert (int(z), w) == (i//4, words[i%4]) and len(a) == len(b) == 972
    with Pool(4) as pool:
        E = np.array(pool.map(row, lines, chunksize=8)).reshape(968, 4, 1458)
    verify(E[:, :, :1305].astype(np.int16))
