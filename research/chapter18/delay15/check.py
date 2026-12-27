"""Weighted identities and independent ghost comparisons on genuine words."""
from collections import Counter
from pathlib import Path
from runpy import run_path
import sys

root=Path(__file__).resolve().parents[1]
previous=run_path(str(root/'cost14/check.py'))
Poly=previous['Poly']
load=run_path(str(root/'prefix/ties.py'))['load']
histories=run_path(str(root/'support/check.py'))['histories']


def certificates():
    # Weights in units d/3. Retaining weight 72 includes the
    # degree-24d+1 comparison since 73*d/3 > 24d+1.
    x,f,h,t=Poly.variables(72,3,7,18,27)
    l=f-x**2
    z=x**3-x**4+x**5+x**6+h
    u=l**3+l**4+(z-l**2)**2
    X=z+l**2
    W=l**3-l**4+t
    R=W-X**2
    v=R**3-R**4-(X**3+X**4+X**5+R**2)**2
    def cut(p,w):
        return {key:c for key,c in p.items() if
                sum(i*j for i,j in zip(key,Poly.weights))<=w}
    assert cut(u,21)==f**3-x**7
    assert cut(W+X**2,21)==f**3
    assert v==u**3-(f**3+x**7)*x**9*u+x**17*f**3-x**15*t
    assert not any(k[2] for k in v)
    print('terms',len(v),'terms with h',sum(bool(k[2]) for k in v),
          'terms with T',[(k,c) for k,c in v.items() if k[3]])


def delay(w,s):
    return w+('212' if s==1 else '121')


def advance(w,s):
    return w+('22' if s==1 else '11'),3-s


def verify(driver):
    api=run_path(str(root/'arcs/check.py'))
    pair=api['ghost_reader'](1297)
    counts=Counter()
    for w,A,B in histories(3):
        s=B[0]
        if not s:
            continue
        r=delay(w,s)
        t=delay(*advance(w,s))
        h=next(((i,x) for i,x in enumerate(pair(r)[0][:434]) if x), (434,0))
        l=next(((i,x) for i,x in enumerate(pair(t)[0]) if x), (1298,0))
        n,c=h
        expected = ((3*n,c) if n<432 else (1296,3-c) if n==432 else
                    (1297,c) if n==433 else (1298,0))
        assert l==expected,(w,h,l,expected)
        counts[n,l[0]]+=1
    print('degree pairs, unit ties at depth 54',sorted(counts.items()))
    words={}
    for e in '12':
        w,s='2111'+e+'21',1
        for j in range(4):
            d=54*3**j
            words[delay(w,s)]=8*d+1
            w,s=advance(w,s)
    for w,(a,b) in load(driver,words):
        k=words[w]
        assert a[k]==2 and not any(a[:k])
        print('delay',w,k,a[k])


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    previous['scalar']()
    certificates()
    verify(sys.argv[1])
