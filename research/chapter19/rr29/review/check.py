"""RR29. Complete fourteen-site masks on E and M with all other sites granted."""
from collections import Counter
from subprocess import check_output, run
from tempfile import TemporaryDirectory
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B check.py directory-of-cuts')
here = Path(__file__).resolve().parent
ops = run_path(str(here.parents[1]/'rr28/ops.py'))
load,chart,filtration,insert,orthogonal,dot,plus,weight,passes,pack = (
    ops[k] for k in ('load','small_chart','filtration','insert','orthogonal',
                     'dot','plus','weight','passes','pack'))


def spaces(cut,control=False):
    pts = load(Path(sys.argv[1])/f'{cut}.txt',276 if cut==36 else 708)
    E,M,O,T = ([p for p in pts if chart(p)==c] for c in 'EMOT')
    assert (len(E),len(M))==(24,36)
    if control:
        assert cut==45 and sum(bool(p[20]) for p in E)==12
        E = sorted(p[:20]+(0,)+p[21:-1]+(0,) for p in E)
        assert len(set(E))==24

    def local(pair,n):
        return tuple({i:v for i,v in B.items() if i<n} for B in pair)

    joint = list(filtration(E+M+O+T,10))
    mixed = list(filtration(M+E+O+T,4))
    table = [local(pair,60) for pair in joint]
    assert len(joint[-1][1])==len(pts)
    assert all(len(C)==len(K) for C,K in table[5:])
    return [local(joint[3],24),local(mixed[4],36),*table[1:5]]


def short_masks(pair,n,limit):
    # RR28 dual test, allowing one more point than in its size-13 exclusion.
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
    print('supports through',limit,sorted(Counter(map(weight,out)).items()))
    return out


def candidates(spaces,label):
    E,M,*table = spaces
    e = short_masks(E,24,8)
    minE = min(map(weight,e))
    m, = short_masks(M,36,14-minE)
    assert weight(m)==6 and minE==(4 if label=='common' else 8)

    lines = []
    for C,K in table:
        lines.append(str(len(C)-len(K)))
        for B in (C,K):
            assert len(B)<=60
            for i in range(60):
                a,b = pack(((u>>i)&1)+2*((v>>i)&1) for u,v in B.values())
                lines.append(f'{a} {b}')
    lines.extend(str(r | m<<24) for r in sorted(e))
    out = check_output([exe],input='\n'.join(lines)+'\n',text=True)
    masks = list(map(int,out.splitlines()))
    assert len(set(masks))==len(masks)==(21 if label=='common' else 3)
    assert all(weight(v)==14 and passes(table,60,v) for v in masks)
    good = sorted(tuple(i for i in range(60) if mask>>i&1) for mask in masks)
    print(label,'joint',len(good),'by E count',
          sorted(Counter(sum(i<24 for i in v) for v in good).items()))
    text = ''.join(' '.join(map(str,v))+'\n' for v in good)
    assert (here/(label+'.txt')).read_text()==text


common = spaces(36)
for first,second in zip(common,spaces(45,True)):
    for B,D in zip(first,second):
        assert len(B)==len(D) and all(not insert(B.copy(),v) for v in D.values())
with TemporaryDirectory() as tmp:
    exe = str(Path(tmp)/'complete')
    run(['c++','-O3','-std=c++17',str(here/'complete.cpp'),'-o',exe],check=True)
    candidates(common,'common')
    candidates(spaces(45),'shifted')
