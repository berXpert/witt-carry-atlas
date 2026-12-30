"""Repack U,V, cross-check earlier cuts and emit the frozen rows."""
from hashlib import sha256
from itertools import product
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
CHAPTER = HERE.parent
sys.path.insert(0, str(CHAPTER))
from suffix27.central import interpolate


def trits(a):
    return ''.join(map(str, a))


def encode(rows):
    return ''.join(line+'\n' for line in rows).encode('ascii')


def split(rows):
    return [[list(map(int, line[k::2])) for line in rows] for k in range(2)]


def earlier(n):
    raw = (CHAPTER/'opposite32'/f'{n}.txt').read_text().splitlines()
    cols = 3**(n-1-(n-1)//2)
    values = []
    for line in raw:
        a, b, f = map(int, line.split())
        assert (a+b-1)%3 == f
        values.append(str((a+b)%3)+str((1-a)%3))
    return [''.join(values[i:i+cols]) for i in range(0, len(values), cols)]


def repack(n, directory):
    raw = (directory/f'raw{n}').read_bytes().splitlines()
    assert len(raw) == 3**(n-2)
    assert all(len(line)==6 and not set(line)-set(b'012') for line in raw)
    step = 3**(n-2-(n-1)//2)
    return [''.join(s.decode() for s in raw[i:i+step]) for i in range(0, len(raw), step)]


def opposite(n, rows):
    j = (n-1)//2
    assert len(rows)==3**j
    assert all(len(r)==2*3**(n-1-j) and not set(r)-set('012') for r in rows)
    words = list(product(range(3), repeat=j))
    index = {x:i for i,x in enumerate(words)}
    pairs = []
    for x in words:
        y = tuple(-v%3 for v in x)
        if x < y:
            pairs.append((index[x],index[y]))
    assert len(pairs)*2 == len(words)-1
    return [[[(a-b)%3 for a,b in zip(m[x],m[y])] for x,y in pairs] for m in split(rows)]


def compare(n, u):
    if n == 12:
        balanced = [i for i,e in enumerate(product(range(3),repeat=6))
                    if all(e.count(v)==2 for v in range(3))]
        assert len(balanced)==90
        rows = (CHAPTER/'balanced28'/'balanced.txt').read_text().splitlines()
        seen = set()
        for s in rows:
            length, x, baseline, cols = s.split()
            if int(length)!=12:
                continue
            c = interpolate([(v-1)%3 for v in u[int(x)]], 6)
            assert trits(c[i] for i in balanced)==cols and str(c[-1])==baseline[-1]
            seen.add(int(x))
        assert seen==set(range(108))
        print('Cycle 28 balanced and all-square',len(seen)*91)
    if n == 13:
        ref = (CHAPTER/'cuts31'/'rect.txt').read_text().splitlines()
        assert len(ref)==len(u)==729
        for row, old in zip(u,ref):
            assert trits((v-1)%3 for v in row[:486]) == old[250:]
        print('Cycle 31 last intercepts',729*486)


def emit(directory, regeneration=None):
    if regeneration is not None:
        for n in range(5,12):
            assert repack(n,regeneration)==earlier(n)
    spots = [tuple(map(int,line.split())) for line in (HERE/'spot.txt').read_text().splitlines()]
    for n in (12,13):
        raw = (HERE/f'pairs{n}.txt').read_bytes()
        rows = raw.decode('ascii').splitlines()
        assert encode(rows)==raw
        if regeneration is not None:
            assert repack(n,regeneration)==rows
        uv = ''.join(rows)
        size = 3**(n-1)
        points = [(x,a,b,f) for m,x,a,b,f in spots if m==n]
        assert [x for x,*_ in points]==[0,1,size//4,size//2,size-2,size-1]
        for x,a,b,f in points:
            assert (a+b-1)%3==f
            assert uv[2*x:2*x+2]==str((a+b)%3)+str((1-a)%3)
        print(n,'GMP words',len(points))
        u,v = opposite(n,rows)
        data = encode(trits(r) for r in u+v)
        (directory/f'{n}.txt').write_bytes(data)
        print(n,'pairs',sha256(raw).hexdigest(),'projection',sha256(data).hexdigest())
        compare(n,split(rows)[0])


if __name__ == '__main__':
    assert __debug__ and len(sys.argv) in (2,3)
    emit(*map(Path,sys.argv[1:]))
