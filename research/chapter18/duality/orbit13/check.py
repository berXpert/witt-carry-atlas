"""Verify D13 measurements and the exact final-interval extension tree."""
from collections import defaultdict
from itertools import product
from multiprocessing import Pool
from pathlib import Path
import subprocess
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / 'orbit9'))
from inputs import np, q12, q256, row
from rows import silent


def read(path):
    weights = np.loadtxt(path, dtype=int)
    assert weights.shape == (1305,) and np.all((0 <= weights) & (weights < 729))
    assert not weights[::3].any()
    return weights[:, None] // 3**np.arange(6) % 3


def retained(D):
    # One representative per projective direction in the output dual.
    P = np.array([v for v in product(range(3), repeat=5)
                  if next((x for x in v if x), 0) == 1])
    assert P.shape == (121, 5)
    U = D[14:] @ P.T % 3
    possible = np.ones((121, 121), dtype=bool)
    for w in range(4):
        x = U[:,w]
        some = np.zeros_like(possible)
        for rows in ([238], [241], [238,241]):
            V = np.delete(x, rows, axis=0)
            if len(rows) == 2:
                V = np.vstack((V, -V.sum(0) % 3))
            linear = (x[rows] == x[np.array(rows)-1]).all(0) & (V.sum(0) % 3 == 0)
            G = V.T @ V % 3
            single = linear & (G.diagonal() == 0)
            cubic = (V.T**2 @ V % 3 == 0)
            some |= single[:,None] & single[None,:] & (G == 0) & cubic & cubic.T
        possible &= some
    return int(possible.diagonal().sum()), int(np.triu(possible,1).sum())


def verify(E, driver):
    X = (E - E[257]) % 3
    cols = np.flatnonzero(X[14:].any(axis=(0, 1)))
    X = X[:, :, cols]
    powers = 3**np.arange(5)
    ref = read(here.parent / 'orbit12' / 'weights.txt')
    D = X @ ref[cols, :5] % 3
    assert len(cols) == 324
    assert all(len(set(v)) == 220 for v in (D[37:] @ powers).T)
    print('D12 surviving directions and pairs', retained(D))
    assert len({q12(z) for z in range(14, 258)}) == 1
    assert [(i,j) for i in range(14,258) for j in range(14,i)
            if q256(i)==q256(j)] == [(252,251), (255,254)]
    for name in ('gram', 'relaxed'):
        L = read(here / (name + '.txt'))
        values = E @ L % 3
        assert np.array_equal((values[37:, :, :5]-values[257, :, :5]) % 3, D[37:])
        assert np.all(L[cols, :5].any(axis=1))
        assert not np.delete(L, cols, axis=0).any()
        print(name, 'surviving directions and pairs',
              retained((values[:,:,:5]-values[257,:,:5]) % 3))
        H = values[:, :, :5] @ powers
        assert all(len(set(v)) == 220 for v in H[37:].T)
        assert np.array_equal(H[254], H[255])
        groups = defaultdict(set)
        refined = {}
        for z in range(258):
            for w in range(4):
                key = w, q12(z), H[z,w]
                groups[key].add(q256(z))
                k = key + (bool(values[z,w,5]),)
                assert refined.setdefault(k, q256(z)) == q256(z)
        assert max(map(len, groups.values())) == 2
        print(name, 'keys', len(groups), 'ambiguous', sum(len(s)==2 for s in groups.values()),
              'refined', len(refined), 'flag support', np.count_nonzero(L[:,5]))
        C = np.delete((values[14:,:,:5]-values[257,:,:5]) % 3, 241, axis=0).transpose(1,0,2)
        mon = np.array([v for v in product(range(3), repeat=5) if sum(v)==3])
        cubic = (C[:,:,None,:] ** mon).prod(3).sum(1) % 3
        sums = np.count_nonzero(C.sum(1) % 3)
        gram = np.count_nonzero(C.transpose(0,2,1) @ C % 3)
        assert (sums == gram == 0) == (name == 'gram')
        assert cubic.any(axis=1).all()
        print('nonzero sums', sums, 'Gram entries', gram,
              'cubics', np.count_nonzero(cubic, axis=1).tolist())

    starts = [int(np.flatnonzero(X[z].any(axis=0))[0]) for z in range(36,257)] + [324]
    for z, (a,b) in enumerate(zip(starts, starts[1:]), 36):
        assert 1 <= b-a <= 2
        block = X[z,:,a:b]
        if b-a == 2:
            assert not block[:2,1].any()
        inputs = np.array(list(product(range(3), repeat=b-a)))
        assert len(set(map(tuple, inputs @ block.T % 3))) == len(inputs)
    assert starts[31] == 71
    data = (D @ powers).astype('u1').tobytes() + X[36:67,:,:71].astype('u1').tobytes()
    output = subprocess.check_output([driver], input=data + bytes(starts[:32]))
    counts = np.fromstring(output, sep=' ', dtype=int).reshape(31,2)
    assert np.array_equal(counts[:,0], np.arange(66,35,-1))
    assert counts[-2:,1].tolist() == [1,0]
    print('extensions 66 down to 36', counts[:,1].tolist())


if __name__ == '__main__':
    lines = Path(sys.argv[1]).read_text().splitlines()
    assert lines.pop() == 'fixed 967' and len(lines) == 3872
    words = silent(13)
    for i, line in enumerate(lines):
        z, w, a, b = line.split()
        assert (int(z), w) == (i//4, words[i%4]) and len(a) == len(b) == 972
    with Pool(4) as pool:
        E = np.array(pool.map(row, lines[:1032], chunksize=8)).reshape(258,4,1458)
    verify(E[:,:,:1305].astype(np.int16), sys.argv[2])
