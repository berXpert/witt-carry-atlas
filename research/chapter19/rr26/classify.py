"""RR26. Test all combinations of necessary equality patterns."""
from collections import Counter
from itertools import product
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv)!=3:
    raise SystemExit('usage: python3 -B classify.py 51.txt witness.txt')
ops = run_path(str(Path(__file__).resolve().parent/'review/check.py'))
filtration,insert = ops['filtration'],ops['insert']
R = ops['load'](sys.argv[1],720)
witness = frozenset(ops['load'](sys.argv[2],192))
groups = {c:[p for p in R if ops['small_chart'](p)==c] for c in 'OEMT'}
O,E,M,T = map(groups.get,'OEMT')
profile = [1,8,19,29,36,35,26,14,5,1,0]


def costs(pts):
    return [len(C)-len(K) for C,K in filtration(pts)]


def columns(rows,n):
    # First n sites are optional. Higher pivots give the rank on
    # fixed sites. Lower pivots already vanish on the fixed sites.
    pivots = [v for i,v in rows.items() if i<n]
    return len(rows)-len(pivots),[
        (sum(((a>>i)&1)<<j for j,(a,b) in enumerate(pivots)),
         sum(((b>>i)&1)<<j for j,(a,b) in enumerate(pivots))) for i in range(n)]


def extra_layouts(P):
    for a,b,c,l,m in product(range(3),repeat=5):
        if a==c:
            continue
        pts = [p for p in P if p[11]==l*p[0]%3 and p[17]==m*p[0]%3 and
               (p[20]==a*p[0]%3 or (p[14]==b*p[0]%3 and p[20]==c*p[0]%3))]
        assert len(pts)==8
        yield pts


def first_loss(table,indices):
    for d,pair in table:
        ranks = []
        for base,cols in pair:
            basis = {}
            for i in indices:
                insert(basis,cols[i])
            ranks.append(base+len(basis))
        if ranks[0]-ranks[1]!=profile[d]:
            return d
    return 0


for mask in range(1,16):
    charts = ''.join(c for i,c in enumerate('OEMT') if mask>>i&1)
    pts = [p for c in charts for p in groups[c]]
    if costs(pts)==profile:
        print('preserving whole charts',charts,len(pts))

choicesE = [[p for p in E if (2*p[14]-p[37]-c*p[0])%3==0] for c in range(3)]
baseM = [p for p in M if p[0]!=p[23] and (p[37]+p[14]+p[45])%3==0]
choicesM = [[p,tuple(-z%3 for z in p)] for p in M if p[0]==p[23]==1]
assert len(baseM)==12 and len(choicesM)==12
seen = set()
freq = Counter()
tested = 0
losses = Counter()
for sign in (1,2):
    half = [p for p in O if p[0]*p[28]%3==sign]
    P = [p for p in O if p not in half]
    fixed = half+baseM
    optional = P+E+[p for p in M if p not in baseM]
    index = {p:i for i,p in enumerate(optional)}
    assert costs(half)[5:]==profile[5:]
    table = [(d,[columns(B,len(optional)) for B in pair])
             for d,pair in enumerate(filtration(optional+fixed,4)) if d]
    before = len(seen)
    for extra,e,m in product(extra_layouts(P),choicesE,choicesM):
        tested += 1
        selected = extra+e+m
        loss = first_loss(table,[index[p] for p in selected])
        losses[loss] += 1
        p = m[0]
        c = (2*p[14]-p[37]-p[45])%3  # normalized representative x=1
        assert (loss==0)==(e==choicesE[c])
        if not loss:
            key = frozenset(fixed+selected)
            assert len(key)==192 and key not in seen
            seen.add(key)
            freq.update(key)
    print('forced xw',sign,'survivors',len(seen)-before)
assert tested==11664 and len(seen)==3888 and witness in seen
print('first loss (0 means success)',sorted(losses.items()))
assert sum(freq.values())==192*len(seen)
assert {p for p in R if freq[p]==len(seen)}==set(baseM)
print('candidates',tested,'distinct optima',len(seen))
for c,pts in groups.items():
    print(c,'frequency and sites',sorted(Counter(freq[p] for p in pts).items()))

# RR25 also needs the full horizontal line over each retained parent.
def horizontal(p):
    return p[2]!=0 and (p[28]!=0 or (p[37]-p[23]*p[0]*p[14])%3!=p[45])


eligible = set(filter(horizontal,R))
assert len(eligible)==384 and witness<=eligible
assert sum(F<=eligible for F in seen)==2916
print('optima inside the RR25 certificate',sum(F<=eligible for F in seen))

# Check the analytic degree-one obstruction on mismatched pairs.
C,K = next(pair for i,pair in enumerate(filtration(R,1)) if i==1)
pack = ops['pack']
assert insert(K.copy(),pack(p[22] for p in reversed(R)))
for c,e in enumerate(choicesE):
    for m in choicesM:
        p = m[0]
        z = (2*p[14]-p[37]-p[45])%3
        def relation(p):
            x,s = p[0],p[23]
            return (p[14]+p[37]+p[45]-p[8]+2*z*(x+s)+(1-c+z)*p[22])%3
        assert not any(map(relation,O+e+baseM+m))
        assert not insert(K.copy(),pack((relation(p)-(z-c)*p[22])%3 for p in reversed(R)))
print('all 36 degree-one relations verified')
