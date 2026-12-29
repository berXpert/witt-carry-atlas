"""RR31. Test local kernels and simultaneous interpolation on every support."""
from collections import Counter
from functools import lru_cache
from itertools import product
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B verify.py directory-of-cuts')
cuts = Path(sys.argv[1])
root = Path(__file__).resolve().parents[1]
ops = run_path(str(root/'rr28/ops.py'))
load,chart,filtration,insert,pack,mul,plus = (
    ops[k] for k in ('load','small_chart','filtration','insert','pack','multiply','plus'))
words = [(),('X','Y'),('XZ','Xv','YZ','Yv'),('XvZ','YvZ','Yvv'),('YvvZ',)]


def selections(case,sign):
    c = int(case[:2])
    m = 6+c//3
    R = load(cuts/f'{c}.txt',276 if c==36 else 708)
    if case=='45-control':
        R = sorted(p[:20]+(0,)+p[21:-1]+(0,) if chart(p)=='E' else p for p in R)
    O,E,M = ([p for p in R if chart(p)==t] for t in 'OEM')
    file = root/'rr29/review'/('shifted.txt' if case=='45' else 'common.txt')
    small = [[(E+M)[int(i)] for i in line.split()] for line in file.read_text().splitlines()]
    other = [p for p in O if p[0]*p[m+5]%3!=sign]
    for j,k,A in product(range(3),range(3 if c==45 else 1),range(3)):
        rows = [p for p in other if p[11]==j*p[0]%3 and (c==36 or p[17]==k*p[0]%3)]
        six = [p for p in rows if p[m-1]==A*p[0]%3]
        pairs = [[p for p in rows if p[20]==C*p[0]%3 and p[14]==B*p[0]%3]
                 for B,C in product(range(3),repeat=2) if C!=A] if case=='45' else [[]]
        for pair,em in product(pairs,small):
            yield tuple(frozenset(p[:m-1]+p[m:-1] for p in six+pair+em if -p[m-1]%3==a)
                        for a in range(3))


def run(case,sign):
    short = case=='36'
    R = load(cuts/('33.txt' if short else '42.txt'),132 if short else 276)
    m = len(R[0])//2
    H = [p for p in R if chart(p)=='O' and p[0]*p[m+5]%3==sign]
    rest = sorted(set(R)-set(H))
    n = len(rest)
    pts = rest+H
    idx = {p:1<<i for i,p in enumerate(rest)}
    # Subtract grid readings to make both classes vanish on the common half.
    cols = {s:pack(f(p)%3 for p in reversed(pts)) for s,f in {
        'X':lambda p:p[5]-p[m+5], 'Y':lambda p:p[8]+p[0]+p[m+6],
        'v':lambda p:p[14], 'Z':lambda p:1}.items()}
    assert all(not (a|b)>>n for a,b in [cols['X'],cols['Y']])
    K = [[v for i,v in rows.items() if i<n] for _,rows in filtration(pts,4)]

    def term(word):
        z = cols['Z']
        for s in word:
            z = mul(z,cols[s])
        return z

    # Coefficient i in the block is the i-th base-three digit of the index.
    vectors = []
    for block in words:
        pool = [(0,0)]
        for word in block:
            v = term(word)
            pool += [plus(t,b) for b in (v,v[::-1]) for t in pool]
        vectors.append(pool)

    @lru_cache(None)
    def lost(mask,d):
        rows = {}
        for a,b in K[d]:
            insert(rows,(a&mask,b&mask))
        return {i for i,(a,b) in enumerate(vectors[d])
                if not insert(rows.copy(),(a&mask,b&mask))}

    def glue(masks,d,local,extra):
        # Interpolate degree-d witnesses with caps (d,d-1+j,d-2+j).
        u,v,w = masks
        def triple(x):
            return (x&u) | ((x&v)<<n) | ((x&w)<<(2*n))
        rows = {}
        for a,b in K[d]:
            insert(rows,(triple(a),triple(b)))
        for a,b in K[d-1+extra]:
            insert(rows,(((a&v)<<n)|((b&w)<<(2*n)),((b&v)<<n)|((a&w)<<(2*n))))
        for a,b in K[d-2+extra] if d+extra>=2 else ():
            insert(rows,(triple(a)&~u,triple(b)&~u))
        return {i for i in local if not insert(rows.copy(),tuple(map(triple,vectors[d][i])))}

    cols['L'] = plus(cols['X'],cols['Y'][::-1] if sign==1 else cols['Y'])

    @lru_cache(None)
    def predicted(size,d):
        if size in (38,74):
            return {(0,0)}
        if size in (32,68):
            basis = [(),('L',),('LZ','Lv'),('LvZ','Yvv'),('YvvZ',)]
        elif size==70:
            basis = [(),(),('Xv',),('XvZ',),()]
        else:
            assert size in (66,64)
            quad = ('Xv','Yv') if size==66 else ('Xv','Yv','LZ')
            basis = [(),(),quad,words[3],words[4]]
        # Compare actual vectors, not just dimensions.
        span = [(0,0)]
        for word in basis[d]:
            v = term(word)
            span += [plus(t,b) for b in (v,v[::-1]) for t in span]
        return set(span)

    hist = Counter()
    seen = set()
    for S in selections(case,sign):
        masks = tuple(sum(idx[p] for p in T) for T in S)
        assert masks not in seen
        seen.add(masks)
        size = len(H)+len(S[0])
        result = []
        for d in range(1,5):
            local = set.intersection(*(lost(mask,d) for mask in masks))
            assert {vectors[d][i] for i in local}==predicted(size,d)
            one = {i for i in local if all('Z' in word or (i//3**j)%3==0
                                          for j,word in enumerate(words[d]))}
            assert glue(masks,d,local,0)=={0}
            assert glue(masks,d,local,1)==one
            result.append(((1,3,9,27,81).index(len(local)),(1,3,9,27,81).index(len(one))))
        hist[size,tuple(result)] += 1
    assert len(seen)=={'36':189,'45-control':567,'45':486}[case]
    for (size,dimensions),count in sorted(hist.items()):
        h,g = zip(*dimensions)
        print(case,'sign',sign,'zero slice',size,'minima',count,'H',*h,'one-step subspace',*g)


for case in ('36','45-control','45'):
    for sign in (1,2):
        run(case,sign)
