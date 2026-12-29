"""RR29. Combine all chart candidates, test full costs and group projected slices."""
from collections import Counter
from functools import lru_cache
from itertools import product
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B classify.py directory-of-cuts')
here = Path(__file__).resolve().parent
old = here.parent/'rr28'
ops = run_path(str(old/'ops.py'))
load,chart,filtration,insert = (ops[k] for k in ('load','small_chart','filtration','insert'))
cuts = Path(sys.argv[1])


@lru_cache(None)
def profile(S):
    pairs = [(len(C),len(K)) for C,K in filtration(sorted(S))]
    assert pairs[-1]==(len(S),len(S))
    return tuple(c-k for c,k in pairs)


def child_test(R,H):
    # High pivots give the fixed half's rank. The remaining rows vanish
    # on H, so their restrictions give exactly the additional rank.
    D = profile(frozenset(R))
    assert profile(frozenset(H))[5:]==D[5:]
    optional = sorted(set(R)-set(H))
    n = len(optional)
    bits = {p:1<<i for i,p in enumerate(optional)}
    table = []
    for d,pair in enumerate(filtration(optional+H,4)):
        if d:
            table.append([(sum(i>=n for i in B),[v for i,v in B.items() if i<n])
                          for B in pair])

    def preserves(extra):
        mask = sum(bits[p] for p in extra)
        for d,pair in enumerate(table,1):
            ranks = []
            for fixed,rows in pair:
                basis = {}
                for a,b in rows:
                    insert(basis,(a&mask,b&mask))
                ranks.append(fixed+len(basis))
            if ranks[0]-ranks[1]!=D[d]:
                return False
        return True
    return preserves


def layouts(P,c,shift):
    for j,k,A in product(range(3),range(3 if c==45 else 1),range(3)):
        rows = [p for p in P if p[11]==j*p[0]%3 and (c==36 or p[17]==k*p[0]%3)]
        six = [p for p in rows if p[c//3+5]==A*p[0]%3]
        assert len(six)==6
        if not shift:
            yield A,None,six,[]
        else:
            for B,C in product(range(3),repeat=2):
                if C!=A:
                    pair = [p for p in rows if p[20]==C*p[0]%3 and p[14]==B*p[0]%3]
                    assert len(pair)==2
                    yield A,C,six,pair


def kernel_test(R):
    # The parent-to-slice kernel lies in the parent-to-O kernel.
    rest = sorted(p for p in R if chart(p)!='O')
    pts = rest+sorted(R-set(rest))
    idx = {p:1<<i for i,p in enumerate(pts)}
    blocks = []
    for d,(C,K) in enumerate(filtration(pts,4)):
        if not d:
            continue
        span = K.copy()
        rows = [v for i,v in sorted(C.items()) if i<len(rest) and insert(span,v)]
        h = len(rows)
        assert h==[2,4,3,1][d-1]
        blocks.append((K,rows))

    @lru_cache(None)
    def kernel(S):
        mask = sum(idx[p] for p in S)
        result = []
        for K,rows in blocks:
            # Attach a low identity block to the h basis rows. Pivots
            # confined to it span all combinations vanishing modulo K.
            h = len(rows)
            basis = {}
            for a,b in K.values():
                insert(basis,((a&mask)<<h,(b&mask)<<h))
            for i,(a,b) in enumerate(rows):
                insert(basis,(((a&mask)<<h)|(1<<i),(b&mask)<<h))
            words = [(0,0)]
            for i,v in basis.items():
                if i<h:
                    words += [ops['plus'](w,t) for w in words for t in (v,v[::-1])]
            assert len(words)==3**(profile(R)[len(result)+1]-profile(S)[len(result)+1])
            result.append(tuple(sorted(words)))
        return tuple(result)
    return kernel


def run(label,size):
    shift = label=='45'
    c = int(label[:2])
    m = 6+c//3
    R = load(cuts/f'{c}.txt',276 if c==36 else 708)
    if label=='45-control':
        R = sorted(p[:20]+(0,)+p[21:-1]+(0,) if chart(p)=='E' else p for p in R)
    O,E,M = ([p for p in R if chart(p)==t] for t in 'OEM')
    file = here/'review'/('shifted.txt' if shift else 'common.txt')
    small = [[(E+M)[int(i)] for i in line.split()] for line in file.read_text().splitlines()]
    assert len(small)==(3 if shift else 21)
    oldR = frozenset(load(cuts/f'{c-3}.txt',132 if c==36 else 276))
    D = profile(oldR)
    Q = profile(frozenset(p for p in oldR if chart(p)=='O'))
    seen,counts,examples = set(),Counter(),{}
    kernel = kernel_test(oldR)
    kernels = {}
    by_sign = {}
    nonzero = set()
    tested = 0
    for sign in (1,2):
        H = [p for p in O if p[0]*p[m+5]%3==sign]
        test = child_test(R,H)
        for A,C,six,pair in layouts([p for p in O if p not in H],c,shift):
            for em in small:
                tested += 1
                extra = six+pair+em
                W = frozenset(H+extra)
                assert len(W)==size
                if not test(extra):
                    continue
                assert W not in seen
                seen.add(W)
                slices,signature = [],[]
                for a in range(3):
                    S = frozenset(p[:m-1]+p[m:-1] for p in W if -p[m-1]%3==a)
                    assert S<=oldR
                    signature.append(kernel(S))
                    cost = profile(S)
                    assert all(q<=z<=d for q,z,d in zip(Q,cost,D))
                    slices.append((len(S),tuple(z-q for q,z in zip(Q,cost))))
                assert sum(n for n,_ in slices)==size
                key = (A==0,C==0,tuple(slices))
                kernels.setdefault(key,Counter())[tuple(signature)] += 1
                nonzero.update(signature[1:])
                assert by_sign.setdefault((key,sign),signature)==signature
                counts[key] += 1
                examples.setdefault((key,sign),W)
    assert frozenset(load(old/'witnesses'/f'witness-{label}.txt',size)) in seen
    print(label,'shared nonzero kernel',len(nonzero)==1)
    assert len(nonzero)==1 and len(seen)==tested
    assert len(seen)=={'36':378,'45-control':1134,'45':972}[label]
    print(label,'tested',tested,'minima',len(seen),'profiles',len({k[2] for k in counts}))
    print('Q',*Q)
    for key,count in sorted(counts.items()):
        assert all(profile(examples[key,s])==profile(frozenset(R)) for s in (1,2))
        a0,c0,slices = key
        print('A zero',a0,'C zero',c0 if shift else '-', 'count',count)
        split = not a0 and (not shift or not c0)
        assert len(kernels[key])==(2 if split else 1)
        if split:
            for sign in (1,2):
                W = examples[key,sign]
                S = sorted({p[:m-1]+p[m:-1] for p in W if not p[m-1]})
                assert kernel(frozenset(S))==by_sign[key,sign][0]
                K = list(filtration(S,1))[1][1]
                for t in (1,2):
                    form = ops['pack']((p[5]+p[m+4]+2*t*p[8])%3 for p in reversed(S))
                    assert bool(insert(K.copy(),form))==(t!=sign)
        print(' kernel triples',len(kernels[key]),'frequencies',
              sorted(Counter(kernels[key].values()).items()),'distinct per slice',
              *[len({z[i] for z in kernels[key]}) for i in range(3)])
        for a,(n,delta) in enumerate(slices):
            print(' slice',a,'parents',n,'above Q',*delta)


for args in [('36',74),('45-control',182),('45',184)]:
    run(*args)
