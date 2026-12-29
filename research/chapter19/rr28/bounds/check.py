"""RR28. Exact supported spaces used in the opposite-sign lower bounds."""
from itertools import product
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B check.py directory-of-cuts')
ops = run_path(str(Path(__file__).resolve().parents[1]/'ops.py'))
load,chart,filtration,pack,insert,multiply,dot = (
    ops[k] for k in ('load','small_chart','filtration','pack','insert','multiply','dot'))


def vector(values):
    # The first site has the lowest bit in the RR28 filtration.
    return pack(reversed(list(values)))


def rank(rows):
    basis = {}
    for row in rows:
        insert(basis,row)
    return len(basis)


def supported(B,n):
    return [v for i,v in B.items() if i<n]


def top(O,rest,m,d):
    # Verify C' and K' on O by their annihilators in top degree.
    n = len(O)
    C,K = list(filtration(O+rest,d))[-1]
    A,B = supported(C,n),supported(K,n)
    assert (len(A),len(B))==(n-1,n-2)
    xw = vector(p[0]*p[m+5]%3 for p in O)
    one = vector(1 for p in O)
    assert rank([xw,one])==2
    assert all(not dot(*xw,*v) for v in A+B)
    assert all(not dot(*one,*v) for v in B)


def check_half(P,rest,indices,shift):
    # After multiplying supported readings by x, the bases are reduced monomials.
    n = len(P)
    x = vector(p[0] for p in P)
    cols = {name:vector(p[i] for p in P) for name,i in indices.items()}
    rules = {2:{'v'},3:{'v','vv'},4:{'vv'}}
    if shift:
        for d in (2,3):
            rules[d].add('h')
    terms = {}
    for e in product(range(2),*([range(3)]*(len(cols)-1))):
        if sum(e)>3:
            continue
        word = ''.join(key*r for key,r in zip(cols,e))
        row = vector(1 for p in P)
        for key in word:
            row = multiply(row,cols[key])
        terms[word] = row
    dims = []
    for d,pair in enumerate(filtration(P+rest,4)):
        if d<2:
            continue
        sizes = []
        for B,skip in zip(pair,(set(),rules[d])):
            expected = [r for w,r in terms.items() if w not in skip and
                        len(w)<=d-1 and (w or d!=2)]
            actual = [multiply(x,r) for r in supported(B,n)]
            assert len(actual)==len(expected)==rank(expected)==rank(actual+expected)
            sizes.append(len(actual))
        dims.append(tuple(sizes))
    return dims


def check(cut,size,k,control=False):
    pts = load(Path(sys.argv[1])/f'{cut}.txt',size)
    m = 6+cut//3
    assert all(len(p)==2*m for p in pts)
    if control:
        assert cut==45
        new = [p[:20]+(0,)+p[21:-1]+(0,) if chart(p)=='E' else p for p in pts]
        assert sum(p!=q for p,q in zip(pts,new))==12 and len(set(new))==size
        pts = new
    shift = cut==45 and not control
    label = '45 control' if control else str(cut)
    O = [p for p in pts if chart(p)=='O']
    rest = [p for p in pts if chart(p)!='O']
    ids = dict(zip('xuvch'[:k+1],[0,11,14,17,20]))
    n = 2*3**k
    assert len(O)==2*n
    top(O,rest,m,2*k+1)
    for sign in (1,2):
        P = [p for p in O if p[0]*p[m+5]%3==sign]
        base = [p for p in pts if p not in P]
        assert len(P)==len({tuple(p[i] for i in ids.values()) for p in P})==n
        assert all(p[0] in (1,2) for p in P)
        dims = check_half(P,base,ids,shift)
        extra = [p for p in P if not p[11] and (k<3 or not p[17]) and
                 (k<4 or not p[20] or (shift and p[20]==p[14]==3-p[0]))]
        assert len(extra)==(8 if shift else 6)
        print(label,'extra half xw',sign,'ranks in degrees 2,3,4',dims)
        if sign==1:
            full = list(filtration(pts))
            assert len(full[-1][1])==size
            profile = [len(C)-len(K) for C,K in full]
        assert [len(C)-len(K) for C,K in filtration(base+extra)]==profile
    print(label,'O top degree',2*k+1,'forced half',n,'minimum with rest granted',n+len(extra))


for args in ((33,132,2),(36,276,3),(42,276,3),(45,708,4)):
    check(*args)
check(45,708,4,control=True)
