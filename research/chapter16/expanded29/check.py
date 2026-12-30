"""Enlarge the fifteen-digit parent population and follow both gap flags."""
from array import array
from collections import Counter
from itertools import product
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path('research/chapter16').resolve()))
from descendants28.check import read, extend, classify, weighted, rank, NEG


def roots(path):
    # Store only the depth and second order. Negation keeps leading zeros.
    a = array('I')
    for line in path.open():
        x, h, p, q = map(int, line.split())
        assert x and h and p and q
        a.extend((x,h))
    assert len(a) == 2*3**13
    kinds = Counter()
    extra = {}
    chosen = {}
    for letters in product('012', repeat=13):
        if letters[-1] == '0':
            continue
        w = ''.join(letters)
        v = w.translate(NEG)
        if w > v:
            continue
        i, j = 2*int(w,3), 2*int(v,3)
        x,h = a[i:i+2]
        X,H = a[j:j+2]
        assert (3*h <= 4*x or h == 2*x) == (3*H <= 4*X or H == 2*X)
        if 3*h <= 4*x or h == 2*x:
            continue
        assert (h < 2*x) == (H < 2*X)
        key = ('mid' if h<2*x else 'above', x!=X, h*X!=H*x)
        kinds[key] += 1
        r, R = min(3*h,6*x), min(3*H,6*X)
        if (x,r) == (X,R):
            continue
        chosen.setdefault(key, w)
        for word,d,k in [(w,x,r),(v,X,R)]:
            for b in '12':
                p,q = (k,4*d) if b=='1' else (4*d,k)
                extra[word+'0'+b] = (2*d,p,q,8*d+k,8*d+k)
    print('root classes', *sorted(kinds.items()))
    print('retained parents', len(extra), 'selected', *sorted(chosen.values()))
    return extra, set(chosen.values())


def check_endpoints(extra, chosen, binary):
    parents = {w:row for w,row in extra.items()
               if w[:13] in chosen or w[:13].translate(NEG) in chosen}
    for data in (parents,extend(parents)):
        n = len(next(iter(data)))
        bins = {}
        for w, (m,*_) in sorted(data.items()):
            cap = ((8*m+4095)//4096)*4096
            bins.setdefault(cap,[]).append(f'{int(w,3)} {m} 1\n')
        seen = set()
        for cap,lines in sorted(bins.items()):
            rows = subprocess.check_output([binary,str(n),str(cap),'1'],input=''.join(lines),text=True)
            for row in rows.splitlines():
                i,*obs = map(int,row.split())
                w = ''.join(str(i//3**j%3) for j in reversed(range(n)))
                assert w not in seen and tuple(obs)==data[w], (w,obs,data[w])
                seen.add(w)
                print(w, *obs, cap, flush=True)
        assert seen == data.keys()


def ablate(old, extra):
    groups = [{}, {}, {}]
    for w, r in extra.items():
        other = extra[w.translate(NEG)]
        i = 0 if r[0] == other[0] else 1 if max(r[1:3]) < 3*r[0] else 2
        groups[i][w] = r
    assert [len(g) for g in groups] == [240, 48, 32]

    def profile(new):
        raw, norm = set(), set()
        for w, (_, _, a, b) in classify(extend(old | new)).items():
            if a:
                raw.add(w)
            if b:
                norm.add(w)
        return tuple((rank(raw, j), rank(norm, j), weighted(raw, norm, j)) for j in (10, 11))

    for take in product(range(2), repeat=3):
        sub = {w:r for i, g in enumerate(groups) if take[i] for w, r in g.items()}
        print('include', *take, *profile(sub))
    hist = Counter()
    for w in extra:
        v = w.translate(NEG)
        if w[-1] == '1' and w < v:
            batch = {a:extra[a] for a in (w, v, w[:-1]+'2', v[:-1]+'1')}
            hist[profile(batch)] += 1
    assert sum(hist.values()) == 80
    print('single batches', *sorted(hist.items()))



def report(data):
    for k in range(4):
        n = 17+2*k
        raw = set()
        norm = set()
        for w,(_,_,a,b) in classify(data).items():
            if a:
                raw.add(w)
            if b:
                norm.add(w)
        print('length', n, 'pairs',len(raw)//2,len(norm)//2)
        assert norm <= raw and len(raw) == 2*(558+264*2**k) and len(norm) == 1132
        for j in range(1, n):
            print(j, rank(raw,j), rank(norm,j), weighted(raw,norm,j),
                  rank([w+'a' for w in raw]+[w+'b' for w in norm],j),
                  rank(['a'+w for w in raw]+['b'+w for w in norm],j))
        data = extend(data)


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) not in (2,3):
        raise SystemExit('Pass atlas13 and optionally the fifteen/measure binary')
    extra,chosen = roots(Path(sys.argv[1]))
    if len(sys.argv)==3:
        check_endpoints(extra, chosen, sys.argv[2])
    else:
        old = read()
        assert old.keys().isdisjoint(extra)
        ablate(old, extra)
        report(extend(old | extra))
