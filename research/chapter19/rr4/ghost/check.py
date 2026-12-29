"""RR4. Print sorted tie rows to stdout and the census to stderr."""
import argparse
import sys
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
from runpy import run_path
from subprocess import check_output

if not __debug__:
    raise RuntimeError('enable assertions')

ROOT = Path(__file__).resolve().parents[3]
support = run_path(str(ROOT/'chapter18/support/check.py'))
A = (1458,1944,2106,2160,2178,2184,2186)
B = (2916,3402,3564,3618,3636,3642,3644)
LIMIT = 11664
BATCH = 16


def batch(item):
    i,words = item
    if args.saved:
        return (args.saved/f'{i}.raw').read_text().splitlines()
    requests = ''.join(f'{w} 4373 2\n' for w in words)
    data = check_output([args.ghost], input=requests, text=True)
    return data.splitlines()


def ghosts(words):
    chunks = [(i,words[i:i+BATCH]) for i in range(0,len(words),BATCH)]
    with ThreadPoolExecutor(args.jobs) as pool:
        for (i,chunk),lines in zip(chunks,pool.map(batch,chunks)):
            assert len(lines) == len(chunk)
            for w,line in zip(chunk,lines):
                a,b = [tuple(map(int,v)) for v in line.split()]
                assert len(a) == len(b) == 4374
                assert all(j in A or not v for j,v in enumerate(a[:2187]))
                assert all(j in B or not v for j,v in enumerate(b[:3645]))
                yield w,a,b


def mul(a,b,n):
    out = defaultdict(int)
    terms = sorted(b.items())
    for i,u in a.items():
        for j,v in terms:
            if i+j >= n:
                break
            out[i+j] += u*v
    return {i:v%3 for i,v in out.items() if v%3}


def graph(a,b):
    # Use the raw parent jets independently of the slot recurrence.
    s = b[2916]
    raw = {i:v for i,v in enumerate(a[:2916]) if v}
    g = {i:s*v%3 for i,v in raw.items()}
    aa = mul(raw,raw,4374)
    e = {i:(s*v-aa.get(i,0))%3 for i,v in enumerate(b) if (s*v-aa.get(i,0))%3}
    assert min(g) == 1458 and min(e,default=4374) >= 3402
    # g^7 = (g^2)^3 g and g^5 = g^3 g^2 in F_3[t].
    g2 = mul(g,g,3888)
    g5 = mul({3*i:v for i,v in g.items()},g2,LIMIT-3402)
    h = Counter(mul({3*i:v for i,v in g2.items()},g,LIMIT))
    h.update(mul(g5,e,LIMIT))
    h.update({3*i:v for i,v in e.items() if 3*i < LIMIT})
    j = min((i for i,v in h.items() if v%3), default=LIMIT)
    return j,h[j]%3


def prediction(a,b):
    g,f = support['read'](a,b)
    for i,(u,v,z) in enumerate(zip(g,f,f[1:]+[0])):
        trit = (u+g[0]*v+z)%3
        if trit:
            return 10935-3**(6-i),trit
    return None


def report(*args):
    print(*args,file=sys.stderr)


def ties():
    sparse = {w:(a,b) for w,a,b in support['histories'](6)}
    words = [''.join(w) for w in product('12', repeat=13)]
    assert sorted(sparse) == words and len(words) == 8192
    pred = {w:prediction(a,b) for w,(a,b) in sparse.items() if b[0]}
    silent = sorted(w for w,p in pred.items() if p is None)
    assert len(silent) == 4
    heads = {}
    for w,a,b in ghosts(silent if args.quick else words):
        aa,bb = tuple(a[i] for i in A), tuple(b[i] for i in B)
        assert sparse[w] == (aa,bb)
        if not bb[0]:
            continue
        heads[w] = graph(a,b)
        if w in silent:
            assert heads[w][0] >= 10935
        else:
            assert heads[w] == pred[w]
    for w in sorted(pred):
        a,b = sparse[w]
        digits = ''.join(f'{u}{v}' for u,v in zip(a[1:],b[1:]))
        h,trit = heads.get(w,pred[w])
        if w in silent:
            report('silent',w,a[0],b[0],digits,'h',h,'raw trit',trit)
        yield w,a[0],b[0],digits,h


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('ghost',help='compiled exploration/fast_suffix.cpp')
parser.add_argument('--jobs',type=int,default=8)
mode = parser.add_mutually_exclusive_group()
mode.add_argument('--quick',action='store_true',help='use ghosts for silent words only')
mode.add_argument('--saved',type=Path,help='input directory with raw 16-word batches named 0.raw, 16.raw, ...')
args = parser.parse_args()
rows = list(ties())
assert len(rows) == 5504
for row in rows:
    print(*row)
report('8192 parents, 5504 ties, censored',sum(h==LIMIT for *_,h in rows))
for h,n in sorted(Counter(row[-1] for row in rows).items()):
    if h < LIMIT:
        report('h',h,'parents',n,'conditional J/d',Fraction(h-4374,275562))
for x,s in product((1,2),repeat=2):
    sector = [(w,p,h) for w,u,v,p,h in rows if (x,s)==(u,v)]
    report('signs',x,s,'words',len(sector),'depths',sorted(Counter(h for w,p,h in sector).items()))
    for k in range(1,7):
        fs = defaultdict(list)
        for w,p,h in sector:
            fs[p[:2*k]].append((w,h))
        conflicts = [min((a,b,p) for a,b in combinations(ws,2) if a[1]!=b[1])
                     for p,ws in fs.items() if len({h for w,h in ws})>1]
        report(' pairs',k,'points',len(fs),'missing',3**(2*k)-len(fs),
               'multiplicities',sorted(Counter(map(len,fs.values())).items()),
               'mixed',len(conflicts),'first',min(conflicts,default=None))
