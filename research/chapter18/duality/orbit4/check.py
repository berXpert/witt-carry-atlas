"""K3 frontier from integer ghosts. All returned arrays use exclusive cuts."""
from itertools import product
from pathlib import Path
from runpy import run_path
import numpy as np

if not __debug__:
    raise RuntimeError("enable assertions")

arc = run_path(str(Path(__file__).resolve().parents[2]/'arcs/check.py'))
read = arc['ghost_reader'](1457)


def power(a, k):
    out = np.zeros_like(a)
    out[0] = 1
    while k:
        if k % 2:
            out = np.convolve(out, a)[:len(a)] % 3
        a = np.convolve(a, a)[:len(a)] % 3
        k //= 2
    return out


def head(row):
    nz = np.flatnonzero(row)
    return (int(nz[0]), int(row[nz[0]])) if len(nz) else None


def graph(w):
    a, b = (np.array(r, dtype=np.int64) for r in read(w))
    assert head(a) == (486, 2) and head(b) == (972, 1)
    a, b = a[486:972], b[972:]
    e = (b-power(a, 2)) % 3
    assert not e[:162].any()
    h = np.convolve(power(a, 5), b)[:486] % 3
    h[::3] = (h[::3]+e[162:324]) % 3
    depth = 3402+head(h)[0]
    h[::3] = e[::3] = 0
    return depth, e, h


def action(u, base):
    # Column j is (t*u)^(base+j), stripped by t^base.
    n = len(u)
    mat = np.zeros((n,n), dtype=np.int64)
    v = power(u, base)
    for j in range(n):
        mat[j:,j] = v[:n-j]
        v = np.convolve(v, u)[:n] % 3
    mat[(-base)%3::3] = 0
    return mat


def root(v, i):
    # The principal-unit group has exponent dividing this power of 3.
    mod = 3
    while mod < len(v):
        mod *= 3
    u = power(v, pow(i, -1, mod))
    assert np.array_equal(power(u, i), v)
    return u


def normalize(e, h, i, j):
    # Choose the root with zero cube slots in e. Pull both jets back.
    u = root(e*int(e[0]) % 3, i)
    assert np.array_equal(action(u, i)[:,0]*e[0] % 3, e)
    a = action(u, j)
    z = h.copy()
    for k in range(len(z)):
        z[k+1:] = (z[k+1:] - z[k]*a[k+1:,k]) % 3
    assert np.array_equal(a @ z % 3, h)
    return z


def stabilizer(i, j, h):
    n = len(h)
    gens = {}
    for d in range(1,n):
        if (i+d) % 3 == 0:
            v = np.zeros_like(h)
            v[0] = v[d] = 1
            u = root(v, i)
            assert head(u[1:])[0]+1 == d
            gens[d] = action(u, j)
    h = h.copy()
    initial = len(gens)
    pivots = []
    for k in range(n):
        # On the stabilizer of previous coefficients the kth change is additive.
        delta = {d:int((a[k] @ h-h[k]) % 3) for d,a in gens.items()}
        moving = [d for d in gens if delta[d]]
        if not moving:
            continue
        pivot = max(moving)
        pivots.append((k, pivot))
        p = gens.pop(pivot)
        # Give the next orbit coordinate its least possible value.
        for _ in range(int(-h[k]*delta[pivot]) % 3):
            h = p @ h % 3
        assert h[k] == 0
        for d in moving:
            if d != pivot:
                for _ in range((-delta[d]*delta[pivot]) % 3):
                    gens[d] = p @ gens[d] % 3
                assert np.array_equal((gens[d] @ h % 3)[:k+1], h[:k+1])
    assert all(np.array_equal(a @ h % 3, h) for a in gens.values())
    assert len(gens)+len(pivots) == initial
    return pivots, sorted(gens), h


def small():
    for n in (8,9,10,11):
        for i in (1,2):
            j = i+3
            h = np.array([(k*k+1) % 3 if (j+k)%3 else 0 for k in range(n)])
            pivots, free, canon = stabilizer(i,j,h)
            images = []
            for tail in product(range(3),repeat=n-1):
                u = np.array((1,)+tail)
                v = power(u,i)
                if all(not x or (i+d)%3 == 0 for d,x in enumerate(v) if d):
                    images.append(action(u,j) @ h % 3)
            assert tuple(canon) == min(map(tuple,images))
            assert len(images) == 3**(len(pivots)+len(free))
            for cut in range(1,n+1):
                assert len({tuple(x[:cut]) for x in images}) == 3**sum(k<cut for k,d in pivots)
    print('short stabilizers verified')


def shift(a,k):
    return np.pad(a[:len(a)-k],(k,0))


def run(w, expected, l):
    depth, e, h = graph(w)
    assert depth == expected and head(e) == head(h) == (296,2)
    r = (h-e) % 3
    assert head(r) == (404,1)
    r2 = (r-2*shift(e,108)) % 3
    assert head(r2) == (l,1)
    v = np.zeros(486, dtype=np.int64)
    v[0:2] = 1
    # Compare the translated residual with the residual of the translates.
    s, t = action(v,972), action(v,3402)
    err = (t @ shift(e,108) - shift(s @ e,108)) % 3
    assert head(err) == (431,2)
    err = (err + t @ shift(e,l-296) - shift(s @ e,l-296)) % 3
    print(w, 'depth', depth, 'third slot', l, 'combined shift error', head(err))
    assert not err[:432].any()
    i, j = 1268, 3698
    h0 = normalize(e[296:], h[296:], i,j)
    pivots, free, canon = stabilizer(i,j,h0)
    # Retest after a simultaneous wild tangent change and renormalization.
    u = np.zeros_like(h0)
    u[[0,1,4,10,31]] = [1,1,2,1,2]
    z = normalize(action(u,i) @ e[296:] % 3, action(u,j) @ h[296:] % 3, i,j)
    new, _, other = stabilizer(i,j,z)
    assert np.array_equal(canon,other)
    assert [k for k,_ in new] == [k for k,_ in pivots]
    print('normalized support', [(k+296,int(a)) for k,a in enumerate(h0) if a])
    print('canonical support', [(k+296,int(a)) for k,a in enumerate(canon) if a])
    print('pivots (H offset, generator)', [(k+296,d) for k,d in pivots])
    print('free', len(free))
    assert (pivots[0][0]+296,len(pivots)) == ((440,6) if l == 428 else (437,15))
    model = np.zeros_like(h0)
    model[0],model[108] = 2,1
    trial, _, _ = stabilizer(i,j,model)
    assert trial[0] == (135,1)
    print('model first pivot', trial[0][0]+296)


if __name__ == '__main__':
    small()
    run('12111222122',3636,428)
    run('12121212212',3618,422)
