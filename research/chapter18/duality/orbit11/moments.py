"""Sparse search and independent check of the final pencil obstruction."""
from itertools import product
from multiprocessing import Pool
from pathlib import Path
import struct
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(root / name) for name in ('orbit10', 'orbit9')]
from verify import eliminate
from inputs import np, q12, q256, row
from rows import silent


def check_last(X, cols, t, Y, M, candidate):
    # Independent scalar row reduction over F_3.
    def rank(a):
        a = a.copy() % 3
        r = 0
        for j in range(a.shape[1]):
            nz = np.flatnonzero(a[r:, j])
            if len(nz):
                i = r + nz[0]
                a[[r, i]] = a[[i, r]]
                a[r] = a[r] * a[r, j] % 3
                a[r+1:] = (a[r+1:] - a[r+1:, j, None]*a[r]) % 3
                r += 1
        return r

    s = sorted(candidate)
    assert len(set(s)) == len(s) == 13 and t == (0, 0, 1, 1)
    m = M[:, s].astype(int)
    g = Y[:, :, s].transpose(0, 2, 1) @ Y[:, :, s] % 3
    ranks = [rank(np.block([[h, m.T], [m, np.zeros((8, 8), int)]]))
             for h in [*g, g[0]+g[1]]]
    assert rank(m) == 5 and ranks == [16, 16, 16, 16, 18]
    print('last support', cols[s].tolist(), 'pattern', t, 'ranks', ranks)


def complete(X,t):
    M=[]
    Y=[]
    forced=[]
    for w,c in enumerate(t):
        x=X[:,w].astype(np.int32)
        drops=[]
        for k,j in enumerate((237,240)):
            if c==k or c==2:
                drops.append(j+1)
                M.append(x[j]-x[j+1])
                forced.append(M[-1])
        y=np.delete(x,drops,axis=0)
        if c==2:
            y=np.vstack((y,-y.sum(0)%3))
        else:
            M.append(y.sum(0)%3)
        Y.append(y)
    return np.array(M,dtype=np.int8)%3,np.array(Y),np.array(forced,dtype=np.int8)%3

def scan(X,cols,driver):
    pairs=((238,237),(241,240))
    D=np.concatenate([X[i]-X[:i][[(i,j) not in pairs for j in range(i)]]
                      for i in range(1,244)]).reshape(-1,324)%3
    ids=D[:,-8:]@3**np.arange(8)
    heads=D[:,:-8]!=0
    counts=heads.sum(1)
    masks=np.array(list(product(range(2),repeat=8)),dtype=np.int8)
    total=np.zeros((3,5),dtype=np.int64)
    cases=0
    for t in product(range(3),repeat=4):
        M,Y,F=complete(X,t)
        _,P=eliminate(F[None,:,-8:]*masks[:,None,:])
        projections=masks[:,:,None]*P
        tail=X[-7:,:,-8:]
        Z=tail.reshape(1,28,8)@projections%3
        Z=Z.reshape(256,7,4,8)
        good=np.ones(256,dtype=bool)
        for i in range(7):
            for j in range(i):
                if (i+237,j+237) not in pairs:
                    good &= (Z[:,i]!=Z[:,j]).any(2).all(1)
        if not good.any():continue
        data=bytearray((Y.transpose(0,2,1)@Y%3).astype('u1').tobytes()+M.tobytes())
        for b,A in zip(masks[good],projections[good]):
            directions=(np.arange(6561)[:,None]//3**np.arange(8)%3).astype(np.int8)
            ix=np.flatnonzero((~(directions@A%3).any(1))[ids])
            ix=ix[np.argsort(counts[ix],kind='stable')]
            data.extend(struct.pack('<Bi',int(b.sum()),len(ix)))
            data.extend(bytes(np.flatnonzero(b).tolist()))
            data.extend(np.packbits(heads[ix],axis=1,bitorder='little').tobytes())
        result = subprocess.run([driver], input=data, capture_output=True, check=True)
        stats = np.fromstring(result.stdout, sep=' ', dtype=np.int64).reshape(-1, 3, 5)
        assert len(stats) == good.sum()
        candidates = result.stderr.splitlines()
        assert len(candidates) == stats[:, :, -1].sum()
        for line in candidates:
            check_last(X, cols, t, Y, M, list(map(int, line.split())))
        total += stats.sum(0)
        cases += len(stats)
    print('pattern-mask cases', cases)
    for size, visits in enumerate(total, 11):
        print('budget', size, 'Gram tests and survivors', visits.tolist())
    assert cases == 91 and total[0, 0] == 4381
    assert total[:, -1].tolist() == [0, 0, 1]


if __name__ == '__main__':
    lines = Path(sys.argv[1]).read_text().splitlines()
    assert lines.pop() == 'fixed 967' and len(lines) == 3872
    words = silent(13)
    assert len(words) == 4
    for i, line in enumerate(lines):
        z, w, a, b = line.split()
        assert (int(z), w) == (i//4, words[i%4]) and len(a) == len(b) == 972
    assert len({q12(z) for z in range(14, 258)}) == 1
    assert [(i,j) for i in range(244) for j in range(i)
            if q256(i+14) == q256(j+14)] == [(238,237), (241,240)]
    with Pool(4) as pool:
        E = np.array(pool.map(row, lines[56:1032], chunksize=8))
    E = E.reshape(244, 4, 1458)[:, :, :1305].astype(np.int16)
    cols = np.flatnonzero((E != E[-1]).any(axis=(0, 1)))
    X = ((E-E[-1]) % 3)[:, :, cols].astype(np.int8)
    assert X.shape == (244, 4, 324) and not X[-7:, :, :-8].any()
    assert sys.byteorder == 'little'
    scan(X, cols, sys.argv[2])
