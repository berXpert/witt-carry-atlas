"""Audit the even levels, using atlas1..12 plus targeted root scans."""
from collections import Counter
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys


def read(folder):
    atlas = {0:[(1,4,0,0)]}
    for n in range(1,13):
        with (folder/f'atlas{n}').open() as f:
            atlas[n] = [tuple(map(int,line.split())) for line in f]
        assert len(atlas[n]) == 3**n
    return atlas


def window(A,n,i,j):
    bound = 10**10
    while n:
        cost = (9,21,27)[j%3]*9**(j//3) if i%3 else 3**(j+1)
        i //= 3
        n -= 1
        j += 1
        bound = min(bound,A[n][i][0]*cost)
    return min(bound,(9,21,27)[j%3]*9**(j//3),3**(j+1))


def select(A):
    levels = {}
    jobs = {'parent':[], 'hi':[], 'lo':[]}
    for n in range(2,13,2):
        ties = {}
        for i,(m,e,p,q) in enumerate(A[n]):
            if not i%3 or e!=2*m:
                continue
            b = 1 if p>q else 2
            r = max(p,q)
            assert 2*m == min(p,q) < r
            w = window(A,n,i,0)
            assert w>4*m and window(A,n,i,1)>=8*m and window(A,n,i,2)>=12*m
            ties[i] = m,b,r
            if i%9 in (1,2) and i//9 in levels.get(n-2,{}):
                continue
            if n==10 and r>=3*m:
                jobs['parent'].append((i,b))
            if n==12:
                if r>=3*m:
                    jobs['hi'].append((i,b))
                elif w<=2*m+r:
                    jobs['lo'].append((i,b))
        levels[n] = ties
    by = {}
    for j,(a,c,r) in levels[10].items():
        by.setdefault((a,c),j)
    jobs['audit'] = sorted((9*j+c,c) for j in by.values() for c in (1,2))
    return levels,jobs


def compute(jobs,chapter,tmp):
    sys.path.insert(0,str(chapter/'mirror7'))
    from gen import build
    src = (chapter/'ancestry/scan.cpp').read_text()
    src = src.replace('p3[18]', 'p3[19]').replace('j<18','j<19')
    (tmp/'base.cpp').write_text(src)
    build(tmp/'base.cpp',tmp)
    code = (tmp/'sample.cpp').read_text().replace('for(cap=256','for(cap=1024')
    for name in ('hi','lo'):
        if name=='lo':
            code = code.replace('i<=n+5','i<=n+4').replace('auto g=child(child(child(z,b),b),0);','').replace('q=ord(g[0])','q=1')
        (tmp/'run.cpp').write_text(code)
        subprocess.run(['g++','-O3','-fopenmp',str(tmp/'run.cpp'),'-lgmpxx','-lgmp','-o',str(tmp/name)],check=True)
    for name,cases in jobs.items():
        binary = 'lo' if name=='lo' else 'hi'
        n = '10' if name=='parent' else '12'
        with (tmp/(name+'.txt')).open('w') as f:
            subprocess.run([str(tmp/binary),n],input=''.join(f'{i} {b}\n' for i,b in cases),
                           text=True,stdout=f,check=True)


def verify(A,levels,jobs,tmp):
    obs = {}
    for name,cases in jobs.items():
        with (tmp/(name+'.txt')).open() as f:
            obs[name] = {i:tuple(map(int,l.split()))[:2] for (i,b),l in zip(cases,f,strict=True)}
        print('scan',name,len(cases))
    print('n ties roots short both-seven high-F high-G mismatched-pairs max-ratio')
    prev = {}
    for n,ties in levels.items():
        orders = {}
        counts = Counter()
        for i,(m,b,r) in ties.items():
            if i%9 in (1,2) and i//9 in prev:
                j = i//9
                a,c,_ = levels[n-2][j]
                x,y = prev[j]
                assert m==2*a and b==i%3
                assert r==(6*a if b==c else x)
                f,g = (14*a,8*a+y) if b==c else (8*a+x,14*a)
            else:
                counts['roots'] += 1
                if n<=8:
                    f = A[n+3][27*i+4*(3-b)][0]
                    g = A[n+4][81*i+12*b][0]
                elif r>=3*m:
                    f,g = obs['parent' if n==10 else 'hi'][i]
                else:
                    if n==10:
                        f = A[12][9*i+3-b][4-b]
                    elif i in obs['lo']:
                        f = obs['lo'][i][0]
                    else:
                        assert window(A,n,i,0)>2*m+r
                        f = 4*m+r
                    assert f<7*m
                    g = f
                assert f==g<=7*m
                assert (r<3*m)==(f<7*m)
                counts['short' if f<7*m else 'both'] += 1
            if n<=10:
                assert f==A[n+2][9*i+3-b][4-b]
            if n<=8:
                assert g==A[n+4][81*i+12*b][0]
            assert 6*m < min(f,g) <= 7*m and max(f,g)<8*m
            counts['F'] += f>7*m
            counts['G'] += g>7*m
            orders[i] = f,g
        if n==12:
            for i,pair in obs['audit'].items():
                assert orders[i]==pair
        miss = 0
        for j in prev:
            a,c,_ = levels[n-2][j]
            f,g = orders[9*j+3-c],orders[9*j+c]
            assert f[0]>f[1]==g[0]==14*a<g[1]
            miss += f[0]!=g[1]
        assert counts['F']==counts['G']==len(prev)
        assert miss==2*len(levels.get(n-4,{}))
        mx = max(Fraction(max(x,y),ties[i][0]) for i,(x,y) in orders.items())
        print(n,len(ties),*(counts[k] for k in ('roots','short','both','F','G')),miss,mx)
        prev = orders


if __name__=='__main__':
    atlas = read(Path(sys.argv[1]))
    levels,jobs = select(atlas)
    with TemporaryDirectory() as tmp:
        compute(jobs,Path(__file__).resolve().parents[1],Path(tmp))
        verify(atlas,levels,jobs,Path(tmp))
