"""RR32. Measure realization by adjoining masked grid readings to child readings."""
from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B verify.py directory-of-cuts')
root = Path(__file__).resolve().parents[1]
cuts = Path(sys.argv[1])
log = StringIO()
with redirect_stdout(log):
    old = run_path(str(root/'rr31/verify.py'))
assert log.getvalue()==(root/'rr31/expected.txt').read_text()
load,chart,filtration,insert = (old[k] for k in ('load','chart','filtration','insert'))


def eliminate(rows,n):
    # Last sites are compulsory. High pivots give their rank. The other
    # rows vanish on them. Transpose just these rows onto optional sites.
    low = [row for i,row in rows.items() if i<n]
    cols = [(sum(((a>>i)&1)<<j for j,(a,b) in enumerate(low)),
             sum(((b>>i)&1)<<j for j,(a,b) in enumerate(low))) for i in range(n)]
    return len(rows)-len(low),cols


def rank(data,selected):
    fixed,cols = data
    B = {}
    for i in selected:
        insert(B,cols[i])
    return fixed+len(B)


def tables(pts,n,m):
    masks = [sum(1<<i for i,p in enumerate(pts) if -p[m-1]%3==r) for r in range(3)]
    layers = list(filtration(pts))
    assert len(layers[-1][0])==len(pts)
    C = [eliminate(B,n) for B,_ in layers]
    out = []
    for d,(_,K) in enumerate(layers):
        # On b=0, restriction of a child grid equation at a=r is a
        # parent grid equation. Every parent equation also lifts.
        L = {}
        for mask in masks:
            for a,b in K.values():
                insert(L,(a&mask,b&mask))
        row = []
        for j in (0,1,2):
            e = min(d+j,len(layers)-1)
            B = layers[e][0].copy()
            before = len(B)
            for v in L.values():
                insert(B,v)
            if j==2:
                assert len(B)==before
            else:
                row.append((C[e],eliminate(B,n)))
        out.append(row)
    return out


def supplements(pts,n,m,sign):
    # D and B are degree-one grid readings vanishing on the fixed half.
    out = []
    for d,(C,K) in enumerate(filtration(pts,3)):
        if not d:
            continue
        candidates = []
        for word in {1:['aD','aB','aaD','aaB'],2:['aDv','aDw','aDs','aBv','aBw'],
                     3:['aDvv']}[d]:
            def local(p):
                x,s,w,v = p[0],p[m],p[m+5],p[14]
                values = dict(D=w-sign*x,B=s+x,v=v,w=w,s=s)
                z = 1
                for letter in word.lstrip('a'):
                    z = z*values[letter]%3
                return z
            values = [local(p) for p in pts]
            assert not any(values[n:])
            assert not insert(K.copy(),old['pack'](reversed(values)))
            reading = old['pack'](z*(-p[m-1])**word.count('a')%3
                                 for z,p in zip(reversed(values),reversed(pts)))
            candidates.append((word,reading))
        out.append(([v for i,v in C.items() if i<n],candidates))
    return out


def basis(rows,mask):
    B = {}
    for a,b in rows[0]:
        insert(B,(a&mask,b&mask))
    return tuple(name for name,(a,b) in rows[1] if insert(B,(a&mask,b&mask)))


def verify(case):
    c = int(case[:2])
    m = c//3+6
    R = load(cuts/f'{c}.txt',276 if c==36 else 708)
    if case=='45-control':
        R = [p[:20]+(0,)+p[21:-1]+(0,) if chart(p)=='E' else p for p in R]
    R = [p for p in R if chart(p)!='T']
    seen,hist,chosen = set(),Counter(),Counter()
    b = [1,2,3,2,1] if c==36 else [1,3,6,7,6,3,1]
    base = [0]+b+[0]*(10-len(b))
    common = [2*i+j for i,j in zip(base,[0]+base)]
    for sign in (1,2):
        H = [p for p in R if chart(p)=='O' and p[0]*p[m+5]%3==sign]
        opt = sorted(set(R)-set(H))
        idx = {(-p[m-1]%3,p[:m-1]+p[m:-1]):i for i,p in enumerate(opt)}
        assert len(idx)==len(opt)
        assert all((p[m-1]+p[-1]+p[m+(9 if c==36 else 10)])%3==0 for p in R)
        tab = tables(opt+H,len(opt),m)
        candidates = supplements(opt+H,len(opt),m,sign)
        for S in old['selections'](case,sign):
            selected = [idx[r,p] for r,T in enumerate(S) for p in T]
            W = frozenset(H+[opt[i] for i in selected])
            assert len(W)=={'36':74,'45-control':182,'45':184}[case] and W not in seen
            seen.add(W)
            sizes = tuple(len(T)+len(H)//3 for T in S)
            same,one = zip(*[[rank(B,selected)-rank(A,selected) for A,B in pair]
                             for pair in tab])
            assert all(0<=b<=a for a,b in zip(same,one))
            mask = sum(1<<i for i in selected)
            extra = tuple(basis(r,mask) for r in candidates)
            assert list(same)==[z+t for z,t in zip(common,[0,*map(len,extra)]+[0]*7)]
            assert list(one)==[v+2*(case=='45' and d==1) for d,v in enumerate(base)]
            chosen[sizes[0],extra] += 1
            hist[sizes,same,one] += 1
    assert len(seen)=={'36':378,'45-control':1134,'45':972}[case]
    print(case,'minima',len(seen),'patterns',len(hist))
    for (sizes,same,one),count in sorted(hist.items()):
        print('sizes',*sizes,'count',count)
        print('cokernel',*same,'total',sum(same))
        print('parent only',*[i+j for i,j in zip(same,[0]+common)])
        print('after one',*one,'total',sum(one))
    for (size,extra),count in sorted(chosen.items()):
        print('supplements',size,count,*extra)


for case in ('36','45-control','45'):
    verify(case)
