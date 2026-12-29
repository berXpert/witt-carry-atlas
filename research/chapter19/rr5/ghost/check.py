"""RR5. Stdout holds sorted tie rows and stderr the replay summary."""
import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
from runpy import run_path
from subprocess import check_output
import sys
from time import perf_counter

if not __debug__:
    raise RuntimeError('enable assertions')

ROOT = Path(__file__).resolve().parents[3]
support = run_path(str(ROOT/'chapter18/support/check.py'))
A = tuple(6561-3**i for i in reversed(range(8)))
B = tuple(10935-3**i for i in reversed(range(8)))
SILENCE = 32805
LIMIT = 34992


def ghost(w):
    line = check_output([args.ghost],text=True,input=f'{w} 13121 2\n')
    a,b = [tuple(map(int,v)) for v in line.split()]
    assert len(a) == len(b) == 13122
    assert all(i in A or not v for i,v in enumerate(a[:6561]))
    assert all(i in B or not v for i,v in enumerate(b[:10935]))
    return a,b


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
    s = b[8748]
    raw = {i:v for i,v in enumerate(a[:8748]) if v}
    g = {i:s*v%3 for i,v in raw.items()}
    aa = mul(raw,raw,13122)
    e = {i:(s*v-aa.get(i,0))%3 for i,v in enumerate(b) if (s*v-aa.get(i,0))%3}
    assert min(g) == 4374 and min(e,default=13122) >= 10206
    # g^7 = (g^2)^3 g and g^5 = g^3 g^2 in F_3[t].
    g2 = mul(g,g,11664)
    g5 = mul({3*i:v for i,v in g.items()},g2,LIMIT-10206)
    h = Counter(mul({3*i:v for i,v in g2.items()},g,LIMIT))
    h.update(mul(g5,e,LIMIT))
    h.update({3*i:v for i,v in e.items() if 3*i < LIMIT})
    j = min((i for i,v in h.items() if v%3), default=LIMIT)
    return j,h[j]%3




def direct(w):
    a,b = ghost(w)
    return (tuple(a[i] for i in A),tuple(b[i] for i in B)),graph(a,b)


def prediction(a,b):
    g,f = support['read'](a,b)
    for i,(u,v,z) in enumerate(zip(g,f,f[1:]+[0])):
        trit = (u+g[0]*v+z)%3
        if trit:
            return SILENCE-3**(7-i),trit
    return None


def report(*args):
    print(*args,file=sys.stderr)


def ties():
    sparse = {w:(a,b) for w,a,b in support['histories'](7)}
    assert list(sparse) == [''.join(w) for w in product('12',repeat=15)]
    pred = {}
    controls = {}
    silent = []
    for w,(a,b) in sparse.items():
        if not b[0]:
            continue
        p = pred[w] = prediction(a,b)
        if p is None:
            silent.append(w)
        else:
            controls.setdefault((a[0],b[0],p[0]),w)
    assert len(pred) == 21760 and len(silent) == 56
    report('32768 parents, 21760 ties, silent',len(silent),'controls',len(controls))
    inputs = silent + list(controls.values())
    with ThreadPoolExecutor(args.jobs) as pool:
        for w,(ab,head) in zip(inputs,pool.map(direct,inputs)):
            assert ab == sparse[w]
            if pred[w] is None:
                assert head[0] >= SILENCE
                pred[w] = head
            else:
                assert head == pred[w]
            report('raw',w,*head)
    for w,(h,c) in pred.items():
        a,b = sparse[w]
        digits = ''.join(f'{u}{v}' for u,v in zip(a[1:],b[1:]))
        yield w,a[0],b[0],digits,h,c


def conflict(ws,i):
    # Ordered histories. If any two disagree, one disagrees with the first.
    if ws:
        return next(((ws[0],b) for b in ws[1:] if b[i]!=ws[0][i]),None)


def summarize(rows):
    report('censored',sum(h==LIMIT for *_,h,c in rows))
    for h,n in sorted(Counter(r[4] for r in rows).items()):
        if h < LIMIT:
            report('h',h,'parents',n,'conditional J/d',Fraction(h-13122,826686))
    assert all(h<LIMIT for *_,h,c in rows), 'separate censored heads before testing conflicts'
    for x,s in product((1,2),repeat=2):
        sector = [(w,p,h,c) for w,u,v,p,h,c in rows if (x,s)==(u,v)]
        report('signs',x,s,'words',len(sector),'depths',sorted(Counter(h for w,p,h,c in sector).items()))
        for k in range(1,8):
            fs = defaultdict(list)
            for w,p,h,c in sector:
                fs[p[:2*k]].append((w,h,c))
            report(' pairs',k,'points',len(fs),'missing',3**(2*k)-len(fs),
                   'multiplicities',sorted(Counter(map(len,fs.values())).items()))
            mixed = [p for p,ws in fs.items() if len({h>=SILENCE for w,h,c in ws})>1]
            assert bool(mixed) == (k<4)
            report('  silence mixed',len(mixed),sorted(mixed))
            for name,i in [('depth',1),('trit',2)]:
                for subset in ('all','nonsilent'):
                    mixed = {}
                    for p,ws in fs.items():
                        if subset=='nonsilent':
                            ws = [r for r in ws if r[1]<SILENCE]
                        pair = conflict(ws,i)
                        if pair:
                            mixed[p] = pair
                    report(' ',name,subset,'mixed',len(mixed),'first',
                           min(((a,b,p) for p,(a,b) in mixed.items()),default=None))
                    if subset=='all':
                        for p,(a,b) in sorted(mixed.items()):
                            report('   witness',p,*a,*b)
        for p,ws in sorted(fs.items()):
            if ws[0][1] < SILENCE:
                continue
            assert all(h>=SILENCE for w,h,c in ws)
            report('  silent fiber',p,sorted(Counter((h,c) for w,h,c in ws).items()))
            for name,test in [('depth',lambda a,b:a[1]!=b[1]),
                              ('fixed-depth-trit',lambda a,b:a[1]==b[1] and a[2]!=b[2])]:
                candidates = [(sum(u!=v for u,v in zip(a[0],b[0])),a,b)
                              for a,b in combinations(ws,2) if test(a,b)]
                if candidates:
                    assert min(candidates)[0] == 1
                    report('   closest',name,min(candidates))


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('ghost',help='compiled exploration/fast_suffix.cpp')
parser.add_argument('--jobs',type=int,default=6)
parser.add_argument('--benchmark',action='store_true')
args = parser.parse_args()
if args.benchmark:
    t0 = perf_counter()
    a,b = ghost('111111111111121')
    t1 = perf_counter()
    head = graph(a,b)
    t2 = perf_counter()
    assert (a[4374],b[8748],head) == (2,2,(32076,1))
    print('ghost + decode',t1-t0,'graph',t2-t1,'seconds')
else:
    rows = list(ties())
    for row in rows:
        print(*row)
    summarize(rows)
