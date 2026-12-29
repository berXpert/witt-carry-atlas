"""Verify the D10 certificate and the support obstruction."""
from itertools import product
from multiprocessing import Pool
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'orbit9'))
from inputs import np, q12, q256, row
from rows import silent
from fixed import search


def certificate(E):
    weights = np.loadtxt(Path(__file__).with_name('six.txt'), dtype=int)
    assert weights.shape == (1305,) and np.all((0 <= weights) & (weights < 729))
    digits = 3**np.arange(6)
    codes = E @ (weights[:, None] // digits % 3) % 3 @ digits
    keys = {}
    for z in range(968):
        for w in range(4):
            k = q12(z), w if q12(z) < 3 else min(w, 3-w), codes[z, w]
            assert keys.setdefault(k, (w, q256(z))) == (w, q256(z))
    print('six forms, positions', np.count_nonzero(weights), 'keys', len(keys))


def eliminate(a):
    # Simultaneously quotient by each batch member's row space.
    n, m, d = a.shape
    proj = np.tile(np.eye(d,dtype=np.int8),(n,1,1))
    idx = np.arange(n)
    ranks = np.zeros(n,dtype=int)
    for i in range(m):
        v = a[:,i,:].copy()
        j = np.argmax(v!=0,axis=1)
        v *= v[idx,j,None]
        ranks += v.any(axis=1)
        a = (a-a[idx,:,j,None]*v[:,None,:])%3
        proj = (proj-proj[idx,:,j,None]*v[:,None,:])%3
    return ranks, proj

def test(X,t,sets):
    passed = 0
    pairs = (237,240)
    rows = np.array([X[j]-X[j+1] for j in pairs])
    # Sum and Gram of the 243-row completion for suffix zero.
    for extra in product(range(2),repeat=4):
        constraints = []
        for w,i in enumerate(t):
            constraints.append(rows[i,w])
            constraints.append(rows[1-i,w] if extra[w] else
                               (X[:,w].sum(0)-X[pairs[i]+1,w])%3)
        M = np.array(constraints,dtype=np.int8)%3
        r,P = eliminate(M[:,sets].transpose(1,0,2))
        keep = r <= 6
        if not keep.any():continue
        Y = np.delete(X[:,0].astype(int),[j+1 for j in pairs] if extra[0] else [pairs[t[0]]+1],axis=0)
        if extra[0]:
            Y = np.vstack((Y,-Y.sum(0)%3))
        c = sets[keep]
        U = P[keep]
        g = (Y.T@Y%3).astype(np.int8)[c[:,:,None],c[:,None,:]]
        s,_ = eliminate((U.transpose(0,2,1)@g%3@U)%3)
        passed += len(c)
        # Ambient dimension 11-r, required totally isotropic dimension 5.
        assert np.all(s > 2*(6-r[keep]))
    return passed


def obstruction(E):
    cols = np.flatnonzero((E[14:] != E[257]).any(axis=(0, 1)))
    X = ((E[14:258] - E[257]) % 3)[:, :, cols].astype(np.int8)
    assert X.shape == (244, 4, 324) and not X[-7:, :, :-8].any()
    assert len(set(q12(z) for z in range(14, 258))) == 1
    pairs = [(i, j) for i in range(244) for j in range(i)
             if q256(i+14) == q256(j+14)]
    assert pairs == [(238, 237), (241, 240)]
    D = np.concatenate([X[i] - X[:i][[(i, j) not in pairs for j in range(i)]]
                        for i in range(1, 244)]).reshape(-1, 324) % 3
    Y = X[-7:, :, -8:]
    masks = candidates = passed = 0
    for t in product(range(2), repeat=4):
        R = np.array([Y[i*3, w] - Y[i*3+1, w] for w, i in enumerate(t)]) % 3
        for bits in product(range(2), repeat=8):
            b = np.array(bits, dtype=np.int8)
            _, P = eliminate((R*b)[None, :, :])
            Z = (Y*b) @ P[0] % 3
            if any((Z[i] == Z[j]).all(axis=1).any()
                   for i in range(7) for j in range(i)
                   if (i+237, j+237) not in pairs):
                continue
            masks += 1
            tail = (D[:, -8:]*b) @ P[0] % 3
            S = search(D[~tail.any(axis=1), :-8], cols[:-8], 11-sum(bits))
            if not S:
                continue
            selected = tuple(map(int, cols[-8:][b != 0]))
            assert all(len(s)+len(selected) == 11 for s in S)
            candidates += len(S)
            sets = np.searchsorted(cols, [s+selected for s in sorted(S)])
            passed += test(X, t, sets)
            print('choices', ''.join(map(str, t)), 'tail', selected, 'sets', len(S))
    print('viable masks', masks, 'candidates', candidates,
          'rank survivors', passed, 'Gram survivors 0')
    assert (masks, candidates) == (44, 4381)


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
    E = E[:, :, :1305].astype(np.int16)
    assert np.all(E[257:] == E[257])
    certificate(E)
    obstruction(E)
