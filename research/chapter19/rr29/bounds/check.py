"""RR29. Verify the equality argument and test every resulting O layout."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B check.py directory-of-cuts')
root = Path(__file__).resolve().parents[2]
ops = run_path(str(root/'rr28/ops.py'))
load,chart,filtration,passes,pack,insert,dot = (
    ops[k] for k in ('load','small_chart','filtration','passes','pack','insert','dot'))


def buckets():
    pairs = list(product((1,2),range(3)))
    rows = [pack(f(x,v)%3 for x,v in pairs)
            for f in (lambda x,v:1,lambda x,v:x,lambda x,v:v,
                      lambda x,v:x*v,lambda x,v:v*v,lambda x,v:x*v*v)]
    basis = {}
    assert all(insert(basis,row) for row in rows)
    assert [dot(*rows[0],*r) for r in rows]==[0,0,0,0,1,0]
    assert all(dot(*rows[1],*r)==0 for r in rows[:5])
    for a,b,h,j in product(range(3),repeat=4):
        if (a+b)%3==1 and (a*h+b*j)%3==(a*h*h+b*j*j)%3==0 and (h or j):
            assert (h==0 and a==1 and b==0) or (j==0 and b==1 and a==0)
    print('six-bucket interpolation, annihilator and double-bucket moments passed')


def layouts(cut,control):
    # Extra points use coordinates x, U18, U27, U36 and (if present) U45.
    for J,K in product(range(3),repeat=2):
        base = [(x,J*x%3,v,K*x%3) for x,v in product((1,2),range(3))]
        if cut==36:
            yield base
            continue
        for A in range(3):
            six = [row+(A*row[0]%3,) for row in base]
            if control:
                yield six
                continue
            for B,C in product(range(3),repeat=2):
                if A!=C:
                    yield six+[(x,J*x%3,B*x%3,K*x%3,C*x%3) for x in (1,2)]


def tests(rows):
    # RR28 supported monomial tests projected onto x,v,h and optional u.
    cols = [pack(reversed(column)) for column in zip(*rows)]
    for d,deleted in ((4,{'vv'}),(3,{'v','vv','h'}),(2,{'v','h'})):
        C,K = [],[]
        for powers in product(range(2),*([range(3)]*(len(cols)-1))):
            if sum(powers)>d-1 or (d==2 and not sum(powers)):
                continue
            term = (1<<len(rows))-1,0
            for col,k in zip(cols,powers):
                for _ in range(k):
                    term = ops['multiply'](term,col)
            C.append(term)
            if ''.join(s*k for s,k in zip('xvhu',powers)) not in deleted:
                K.append(term)
        yield C,K,len(deleted)


def valid(table,mask):
    def rank(rows):
        basis = {}
        for a,b in rows:
            insert(basis,(a&mask,b&mask))
        return len(basis)
    return all(rank(C)-rank(K)==n for C,K,n in table)


def projections():
    rows = list(product((1,2),range(3),range(3)))
    table = list(tests(rows))
    def choices(k):
        for idx in combinations(range(18),k):
            if valid(table,sum(1<<i for i in idx)):
                yield frozenset(rows[i] for i in idx)
    assert not any(choices(7))
    good = set(choices(8))
    assert len(good)==18 and good=={
        frozenset((x,v,h) for x,u,v,c,h in pts) for pts in layouts(45,False)}
    template = list(product((1,2),range(3),(0,)))+[(1,0,1),(2,0,2)]
    table = list(tests([row+(u,) for row in template for u in range(3)]))
    lifts = {a for a in product(range(3),repeat=8)
             if valid(table,sum(1<<(3*i+u) for i,u in enumerate(a)))}
    assert lifts=={tuple(J*x%3 for x,v,h in template) for J in range(3)}
    print('45 projected layouts',len(good),'normalized lifts per additional coordinate',len(lifts))


def check(cut,control=False):
    m = 6+cut//3
    rows = load(Path(sys.argv[1])/f'{cut}.txt',276 if cut==36 else 708)
    if control:
        rows = [p[:20]+(0,)+p[21:-1]+(0,) if chart(p)=='E' else p for p in rows]
    assert all(len(p)==2*m for p in rows) and len(set(rows))==len(rows)
    hist = Counter()
    for sign in (1,2):
        P = [p for p in rows if chart(p)=='O' and p[0]*p[m+5]%3==sign]
        n = len(P)
        index = {(p[0],)+p[11:m:3]:i for i,p in enumerate(P)}
        assert len(index)==n==(54 if cut==36 else 162)
        table = list(filtration(P+[p for p in rows if p not in P]))
        assert len(table[-1][1])==len(rows)
        seen = set()
        for points in layouts(cut,control):
            mask = sum(1<<index[p] for p in points)
            assert len(set(points))==len(points)==(8 if cut==45 and not control else 6)
            assert mask not in seen and passes(table,n,mask)
            seen.add(mask)
            hist[tuple(sum(-p[-1]%3==a for p in points) for a in range(3))] += 1
        assert len(seen)==(9 if cut==36 else 27 if control else 162)
    print(cut,'control' if control else 'actual','O layouts',sum(hist.values()),
          'extra slice sizes and counts',sorted(hist.items()))


buckets()
projections()
check(36)
check(45)
check(45,True)
