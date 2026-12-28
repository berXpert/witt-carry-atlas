"""Reconstruct negative-silent histories with a fixed positive surplus."""
from collections import Counter
from functools import lru_cache
from pathlib import Path
from runpy import run_path
from subprocess import check_output
import sys
import numpy as np

if not __debug__:
    raise RuntimeError("enable assertions")

root = Path(__file__).resolve().parents[2]
sparse = run_path(str(root/'blocks/predict.py'))


def silent(length):
    return [w for w in sparse['words'](length)
            if sparse['quiet'](*sparse['slots'](w))]


def mul(a,b,n):
    if n < 500:
        return np.convolve(a,b)[:n] % 3
    # Pack coefficients with room for 4*n in every slot.
    assert n <= 13122 and len(a)+len(b)-1 >= n
    x,y = (int.from_bytes(r[:n].astype('<u2').tobytes(), 'little') for r in (a,b))
    p = ((x*y) & ((1 << (16*n))-1)).to_bytes(2*n,'little')
    return np.frombuffer(p,dtype='<u2').astype(np.int32)%3


def cube(a,n):
    z = np.zeros(n, dtype=np.int32)
    z[::3] = a[:len(z[::3])]
    return z


def extend(a,b,m,pair,n):
    """Input origins 2m,4m. Output origins 6m,12m."""
    i,j = map(int,pair)
    need = max(n-2*m, (n+2)//3)
    assert n <= 6*m and min(len(a),len(b)) >= need
    a,b = a[:need],b[:need]
    y = (b-i*mul(a,a,need)) % 3
    x,v = cube(a,n),cube(y,n)
    if n > 2*m:
        h = n-2*m
        a4 = mul(x,a,h)
        x[2*m:] += i*a4-j*mul(y,y,h)
    if n > 4*m:
        x[4*m:] += mul(a4,a,n-4*m)
        v[4*m:] += j*mul(v,y,n-4*m)
    return x%3,v%3


def head(a):
    pos = np.flatnonzero(a)
    if len(pos):
        i = int(pos[0])
        return i,int(a[i])


def graph(a,b,m):
    n = len(a)
    assert m < n <= 2*m and len(b) == n
    x,s = int(a[0]),int(b[0])
    assert x and s
    a2 = mul(a,a,n)
    e = (s*b-a2) % 3
    assert not e[:2*m//3].any()
    h = mul(mul(a2,b,n),cube(a,n),n)
    h[::3] = (h[::3]+e[2*m//3:2*m//3+len(h[::3])]) % 3
    assert not h[:m].any() and h.any()
    i,c = head(h)
    e[::3] = h[::3] = 0
    return x,s,i-m,x*s*c%3,e,h


@lru_cache(None)
def ghosts(word,cut=4374):
    data = check_output([sys.argv[1]],input=f'{word} {cut-1} 2\n'.encode())
    a,b = (np.frombuffer(s,dtype=np.uint8).astype(np.int32)-48 for s in data.split())
    assert len(a)==len(b)==cut
    return a[1458:2916],b[2916:]


def arbitrary():
    words = silent(13)
    assert len(words)==4
    step,read,state = run_path(str(root/'decoder/deep.py'))['machine'](458)
    counts = Counter()
    for z in range(1000):
        for w in words:
            row = state
            for digit in w[:9]:
                row = step(row)[int(digit)]
            a = np.array(read(row),dtype=np.int32)
            b = (np.array(read(step(row)[0]),dtype=np.int32)-a)%3
            a,b = extend(a[162:],b[324:],81,w[9:11],297)
            a,b = extend(a,b,243,w[11:],783)
            if z<5:
                aa,bb = ghosts('0'*z+w)
                assert np.array_equal(a,aa[:783]) and np.array_equal(b,bb[:783])
            x,s,r,c,e,h = graph(a,b,729)
            assert r == 27 and head(e) == (782,2) and head(h) == (782,1)
            counts[w,x,s,r,c,head(e),head(h)] += 1
        nxt = step(state)[0]
        if nxt == state:
            assert z == 224 and len(counts) == 4
            print('zero fixed point',z)
            for k,v in sorted(counts.items()):
                print(k,v)
            return
        state = nxt
    raise AssertionError('no fixed point')


if __name__ == '__main__':
    arbitrary()
