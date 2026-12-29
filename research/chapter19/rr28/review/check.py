"""RR28. Necessary support on the equal and mixed charts combined."""
from collections import Counter
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B check.py directory-of-cuts')
ops = run_path(str(Path(__file__).resolve().parents[1]/'ops.py'))
load,chart,filtration,insert,orthogonal,dot,plus,weight,passes,complete = (
    ops[k] for k in ('load','small_chart','filtration','insert','orthogonal',
                     'dot','plus','weight','passes','complete'))


def supported(pair,n):
    return tuple({i:v for i,v in B.items() if i<n} for B in pair)


def spaces(cut,size,control=False):
    pts = load(Path(sys.argv[1])/f'{cut}.txt',size)
    E,M,O,T = ([p for p in pts if chart(p)==c] for c in 'EMOT')
    assert (len(E),len(M))==(24,36)
    if control:
        assert cut==45 and sum(bool(p[20]) for p in E)==12
        E = sorted(p[:20]+(0,)+p[21:-1]+(0,) for p in E)
        assert len(set(E))==24
    joint = list(filtration(E+M+O+T,4))
    mixed = list(filtration(M+E+O+T,4))
    checks = [supported(joint[3],24),supported(mixed[4],36)]
    checks.extend(supported(pair,60) for pair in joint[1:])
    print(cut,'control' if control else 'actual',
          [tuple(map(len,pair)) for pair in checks])
    return checks


def short_masks(pair,n,limit):
    C,K = pair
    assert len(C)==len(K)+1
    ker = list(orthogonal(C,n))
    u = next(t for t in orthogonal(K,n) if any(dot(*t,*v) for v in C.values()))

    def extend(w,k):
        if k==len(ker):
            mask = w[0]|w[1]
            if weight(mask)<=limit:
                yield mask
            return
        v = ker[k]
        for z in (w,plus(w,v),plus(w,v[::-1])):
            yield from extend(z,k+1)
    out = set(extend(u,0))
    print('normalized dual representatives',3**len(ker),'supports through',limit,
          sorted(Counter(map(weight,out)).items()))
    return out


def exclude13(e,m,table):
    attempts = 0
    for start in e:
        base = start | m<<24
        for mask in complete(range(60),base,13-weight(base)):
            assert not passes(table,60,mask)
            attempts += 1
    print('size 13 exclusions',attempts)


common = spaces(33,132)
for cut,size in [(36,276),(42,276),(45,708)]:
    other = spaces(cut,size,cut==45)
    for first,second in zip(common,other):
        for B,D in zip(first,second):
            assert len(B)==len(D) and all(not insert(B.copy(),v) for v in D.values())
E,M,*table = common
e = short_masks(E,24,7)
m, = short_masks(M,36,9)
assert min(map(weight,e))==4 and weight(m)==6
exclude13(e,m,table)
E,M,*actual = spaces(45,708)
e = short_masks(E,24,8)
q, = short_masks(M,36,6)
assert min(map(weight,e))==8 and m==q
assert sum(passes(actual,60,r|q<<24) for r in e)==3
print('45 actual minimum E8 M6 choices',3)
