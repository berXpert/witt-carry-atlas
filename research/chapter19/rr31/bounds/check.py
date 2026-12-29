"""RR31. Parent injection, child normal forms, and one-step gluing."""
from collections import defaultdict
from itertools import product
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B check.py directory-of-cuts')
cuts = Path(sys.argv[1])
ops = run_path(str(Path(__file__).resolve().parents[2]/'rr28/ops.py'))
load,chart,filtration,insert,pack,mul = (
    ops[k] for k in ('load','small_chart','filtration','insert','pack','multiply'))


def bases(c):
    # RR30 normal monomials of A, followed by a and a^2 copies of A/(X,Y).
    normal = defaultdict(list)
    for z,v,u,w in product(range(2),range(3),range(3),range(3 if c==45 else 1)):
        for k in range(3):
            word = 'Z'*z+'v'*v+'u'*u+'w'*w+'a'*k
            normal[len(word)].append(word)
    for letter in 'XY':
        for z,v in product(range(2),range(2 if letter=='X' else 3)):
            word = letter+'Z'*z+'v'*v
            normal[len(word)].append(word)
    return normal


def check(c,control=False):
    m = 6+c//3
    parent = load(cuts/f'{c-3}.txt',132 if c==36 else 276)
    R = load(cuts/f'{c}.txt',276 if c==36 else 708)
    if control:
        R = [p[:20]+(0,)+p[21:-1]+(0,) if chart(p)=='E' else p for p in R]
    assert len(set(R))==len(R)
    assert {p[:m-1]+p[m:-1] for p in R}==set(parent)
    delta = int(c==45 and not control)
    for p in R:
        x,s,r,t = p[0],p[m],p[5],p[m+5]
        a,v,b = -p[m-1],p[14],p[m+14]
        assert (p[m+6]+x)**2%3==1 and p[m+6]==0
        assert a*(p[8]+s-x)%3==0
        assert (a*(r-t)+delta*(b*t+(v+x)*r-(x+s)*t))%3==0

    cols = {s:pack(p[i] for p in reversed(R)) for s,i in zip('XYvuw',(5,8,14,11,17))}
    cols['a'] = pack(-p[m-1]%3 for p in reversed(R))
    cols['Z'] = ((1<<len(R))-1,0)

    def value(word):
        z = cols['Z']
        for s in word:
            z = mul(z,cols[s])
        return z

    child = list(filtration(R))
    old = list(filtration(parent))
    assert len(child[-1][1])==len(R) and len(old[-1][1])==len(parent)
    assert not insert(child[2][1].copy(),value('aY'))
    xrel = ops['plus'](value('aX'),value('Xv')) if delta else value('aX')
    assert not insert(child[2][1].copy(),xrel)
    assert not insert(child[3][1].copy(),value('aaa'))
    normal = bases(c)
    assert max(normal)<10
    images,totals,raised = [],[],[]
    for d,(C,K) in enumerate(child):
        rows = K.copy()
        assert all(insert(rows,value(word)) for word in normal[d])
        assert len(rows)==len(C)
        lifted = [w for w in normal[d] if 'a' not in w]
        assert len(lifted)==len(old[d][0])-len(old[d][1])
        images.append(len(lifted))
        totals.append(len(rows)-len(K))
        if d<10:
            nxt = child[d+1][1].copy()
            for word in lifted:
                if 'Z' in word:
                    assert not insert(child[d+1][1].copy(),value(word))
                else:
                    assert insert(nxt,value(word))
            raised.append(len(nxt)-len(child[d+1][1]))
    print(c,'control' if control else 'actual')
    print('parent image',*images)
    print('child',*totals)
    print('parent image after Z',*raised)


check(36)
check(45,True)
check(45)
