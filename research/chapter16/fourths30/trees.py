"""Four-thirds obstructions along every run of unit pairs."""
from pathlib import Path
from fractions import Fraction
from collections import Counter
from runpy import run_path
import sys

sys.path[:0] = ['research/chapter16/census13', 'exploration']
from check import load, word
from two_units import first
lib = run_path('research/chapter16/precursor28/check.py')
mul, mix, cube = [lib[t] for t in ('mul','mix','cube')]


def possible(k,j):
    q = k-j
    if not 0 < q < k:
        return False
    while q<k:
        q *= 3
    return q in (k,2*k)


def state(k,h,p,q):
    return h >= 2*k and 4*(h if h>2*k else max(p,q)) == 9*k


def equal_rows(path,atlas):
    rows = {}
    for line in Path(path).read_text().splitlines():
        if line.split()[1]!='equal':
            continue
        n,_,i,x,h,a,b = line.split()
        n,i,x,h = map(int,(n,i,x,h))
        assert atlas[n][i][:2]==(x,h) and x==h==atlas[n+1][3*i][0]
        j = next(t for t,(v,w) in enumerate(zip(a,b)) if v!=w)
        assert 0<3*j<x and (n,i) not in rows
        rows[n,i] = j
    return rows


def sources(atlas,path):
    equal = equal_rows(path,atlas)
    counts = Counter()
    selected = []
    for n in range(1,14):
        for i,(k,h,p,q) in enumerate(atlas[n]):
            if i%3 and h>=2*k:
                j = h if h>2*k else max(p,q)
                delta = 9*(j-2*k)
                size = 2 if h==2*k else 4
                counts['one from R'] += size
                if delta==2*k or possible(k,delta):
                    counts['one for jets'] += size
                    counts['parent',Fraction(j,k)] += 1
                    for a,order in [(1,p),(2,q)]:
                        if order==2*k:
                            for b in '12':
                                selected.append((word(n,i)+str(a)+'0'+b,k))
            if not i%3 and atlas[n-1][i//3][1]==k:
                r = atlas[n-1][i//3][0]
                assert r>=k
                counts['one from Z'] += 4
                delta = 9*(r-k if r>k else equal.pop((n-1,i//3)))
                if delta==2*k or possible(k,delta):
                    counts['zero parent',Fraction(delta,k)] += 1
                    for a in '12':
                        for b in '12':
                            selected.append((word(n,i)+a+'0'+b,k))
            if i%3 and state(k,h,p,q):
                if i//3%3 and i//9%3:
                    assert state(*atlas[n-2][i//9])
                elif i//3%3:
                    assert h==2*k and k%4==0
                    counts['two'] += 1
                    selected.append((word(n,i),k//4))
                else:
                    r,s = atlas[n-2][i//9][:2]
                    assert n>=3 and i//9%3 and 2*s==3*r and h==2*k
                    counts['one in atlas'] += 1
    assert not equal
    print('sources',counts)
    return selected


def obstruction(s,y,h):
    # Negative powers in a common integer scale. Multiply all poles by
    # three when moving one place further along the inverse Frobenius.
    k = len(s)
    residue = {k-i:(a-b)%3 for i,(a,b) in enumerate(zip(s,y)) if a!=b}
    for level in (1,2,3):
        residue = {3*p:v for p,v in residue.items()}
        for row in (h,y):
            if not residue:
                return 0
            if max(residue)>len(row):
                return level
            c = residue.get(len(row),0)
            if c:
                for i,a in enumerate(row):
                    p = len(row)-i
                    if a:
                        w = (residue.get(p,0)-c*a)%3
                        if w:
                            residue[p] = w
                        else:
                            residue.pop(p,None)
    return 0


def check(selected,records):
    seen = Counter()
    for (s,k),line in zip(selected,records,strict=True):
        a,b = line.split()
        assert len(a)==len(b)==12*k
        assert first(a)[0]==4*k and first(b)[0]==8*k
        m = bytes(map(int,a[4*k:]))
        d = mix(bytes(map(int,b[8*k:])),mul(m,m,4*k),0,-int(b[8*k]),4*k)
        assert not any(d[:k]) and d[k]
        d = d[k:]
        diff = mix(mul(cube(d,3*k),d,3*k),cube(cube(m,3*k),3*k),0,-m[0],3*k)
        j = next(t for t,v in enumerate(diff) if v)
        seen['excess',Fraction(j,k)] += 1
        if possible(k,j):
            # Newton iteration for the monic inverse fourth root.
            root = bytes([1])
            while len(root)<2*k:
                n = min(2*k,2*len(root))
                fourth = mul(cube(root,n),root,n)
                err = mix(bytes([1]),mul(fourth,m,n),0,-m[0],n)
                root = mix(root,mul(root,err,n),0,1,n)
            y = mul(mul(cube(cube(root,k),k),root,k),d,k)
            y = bytes(v*d[0]%3 for v in y)
            assert root[0] == y[0] == 1
            level = obstruction(root[:k],y,mul(root,root,2*k))
            seen['level',level] += 1
            assert level, ('unresolved',s,k)
    print('tested',len(selected),'largest exclusive cutoff',max(k*12 for _,k in selected))
    print(seen)


if __name__=='__main__':
    if not __debug__ or len(sys.argv)!=4:
        raise SystemExit('Supply ATLAS_DIRECTORY, SURVEY and either --emit or a ghost output file')
    from contextlib import redirect_stdout
    with redirect_stdout(sys.stderr if sys.argv[3]=='--emit' else sys.stdout):
        selected = sources(load(Path(sys.argv[1]),13),sys.argv[2])
    if sys.argv[3]=='--emit':
        for s,k in selected:
            print(s,12*k-1,2)
    else:
        with open(sys.argv[3]) as records:
            check(selected,records)
