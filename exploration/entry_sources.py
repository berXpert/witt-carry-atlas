"""Classify opposite-sign 5/3 entries by their source before the last zero.

Requires power_tree 12 7 and fast_suffix. Use --full to compare the
strict windows with genuine Witt polynomials for every resulting entry.
"""
from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction as F
from pathlib import Path
from runpy import run_path
from struct import pack, unpack

from gap_counts import read_tree
from opposite_stems import ghosts, first, frob
from stem_rays import analyze, poly
from overflow08 import require


def prod(a,b,n):
    # Coefficients are trits. No carry between 32-bit convolution slots.
    require(4*n < 2**32)
    fmt = '<%dI' % n
    x,y = (int.from_bytes(pack(fmt,*row[:n]),'little') for row in (a,b))
    buf = (x*y % (1 << (32*n))).to_bytes(4*n,'little')
    return [c%3 for c in unpack(fmt,buf)]


def pw(a,k,n):
    if k == 1:
        return a[:n]
    if k % 3 == 0:
        return frob(pw(a,k//3,n),3,n)
    return prod(a,pw(a,k-1,n),n)


def delta(y,z,t,m,b):
    # Relative order of y^9-b*z^10 or y^5-b*z^6 up to a chosen cutoff.
    n = (2*m//3 if t == 1 else 3*m//5+1)
    A = pw(y,9 if t == 1 else 5,n)
    B = pw(z,10 if t == 1 else 6,n)
    return next(((j,(u-b*v)%3) for j,(u,v) in enumerate(zip(A,B))
                 if (u-b*v)%3),(n,0))


def mix(a,b,offset,factor):
    x = a.copy()
    for j in range(len(a)-offset):
        x[j+offset] = (x[j+offset]+factor*b[j])%3
    return x


def windows(t,m,y,z,b,c):
    k = 2*m if t == 1 else 18*m//5
    n = k//3
    if t == 1:
        A = [(-b*x)%3 for x in pw(z,2,n)]
        H = mix(pw(y,3,2*n),pw(z,4,2*n),2*m//3,b)
    else:
        A = mix(pw(y,3,n),pw(z,4,n),2*m//5,b-c)
        H = mix([(-b*x)%3 for x in pw(z,6,2*n)],pw(z,8,2*n),2*m,c)
    return A,H


def inspect(exe,group,full):
    requests = [(v,e+2*k//3,2) for v,t,m,e,k in group]
    records = []
    checks = []
    for (v,t,m,e,k),(a,h) in zip(group,ghosts(exe,requests)):
        b = int(h[e])
        require(first(a)[0] == m and first(h) == (e,b))
        y = list(map(int,h[e:]))
        z = [(int(x)+int(w))%3 for x,w in zip(a[m:],h[m:])]
        j,lead = delta(y,z,t,m,b)
        r = F(9*j,2*m) if t == 1 else F(15*j,2*m)
        scale = 3-r
        while 0 < scale < 1:
            scale *= 3
        allowed = scale in (1,2)
        if t == 1:
            require(r == F(1,3),v,r)
        if t == 2 and r >= 3:
            require(r != 4 or lead != b, v, r)
        for c in ([0] if t == 1 else [b,3-b]):
            w = v+'0'+str(b)+(str(c) if c else '')
            tag = 'outside' if r < 3 else ('zero' if c == b else 'constant')
            theta = r if tag == 'outside' else None
            if allowed or full or len(w) <= 11:
                x,H = windows(t,m,y,z,b,c)
                if allowed:
                    _,pair,theta = analyze('0'*k+''.join(map(str,x)),'0'*(5*k//3)+''.join(map(str,H)),k)
                    tag = ('outside' if theta else ('constant' if pair[0][0] else 'zero'))
                checks.append((w,k,x,H,tag,theta,b,c,allowed,r,j,lead))
            records.append((v,t,w,tag,r,theta))
    rows = ghosts(exe,[(w,7*k//3-1,2) for w,k,*_ in checks])
    for (w,k,x,H,tag,theta,b,c,allowed,r,j,lead),(a,h) in zip(checks,rows):
        require(first(a)[0] == k and first(h) == (5*k//3,3-int(a[k])),w)
        require(list(map(int,a[k:4*k//3])) == x and list(map(int,h[5*k//3:])) == H,w)
        if tag == 'zero':
            require(b == c and r >= 3)
            m = k*5//18
            gap = min(3*j,8*m//5)
            n = gap+1
            X = list(map(int,a[k:k+n]))
            Y = list(map(int,h[5*k//3:5*k//3+n]))
            expected = (lead*(r <= 4)-b*(r >= 4))%3
            D = [(u+v)%3 for u,v in zip(pw(X,5,n),pw(Y,3,n))]
            require(expected and not any(D[:gap]) and D[gap] == expected,w,r,D[gap],expected)
        if len(w) <= 11 or allowed:
            rho,pair,ob = analyze(a,h,k)
            require(ob == theta,w,ob,theta)
            if pair:
                u = (b-c)%3
                require(pair == ((poly((u,)),(1,)),(poly((0,-u*u)),(1,))),w)
    return records,len(checks)


def tree_audit(tree,exe,jobs,full):
    d = read_tree(tree)
    require(all(2*d[v+'0'] < 3*m for v,m in d.items()
                if len(v) < 11 and v.endswith(('1','2'))))
    sources = []
    for v,m in d.items():
        if not v.endswith(('1','2')) or len(v) > 11:
            continue
        e = min(d[v+'1'],d[v+'2'])
        if 9*e == 10*m:
            sources.append((v,1,m,e,2*m))
        if 5*e == 6*m:
            sources.append((v,2,m,e,18*m//5))
    print('sources',Counter(t for _,t,*_ in sources),flush=True)
    groups = [sources[i:i+20] for i in range(0,len(sources),20)]
    out,checked = [],0
    with ThreadPoolExecutor(jobs) as pool:
        for rows,n in pool.map(lambda g:inspect(exe,g,full),groups):
            out.extend(rows)
            checked += n
    # Reverse check using only the two unit children, then compare both signs.
    crossing = {w for w,k in d.items() if len(w) <= 11 and w.endswith(('1','2'))
                and len(w.rsplit('0',1)[-1]) <= 2 and 3*min(d[w+'1'],d[w+'2']) == 5*k}
    early = {w for v,t,w,*_ in out if len(w)<=11}
    other = {v+'0'+str(3-int(w[len(v)+1]))+w[len(v)+2:]
             for v,t,w,*_ in out if len(w)<=11}
    require(early.isdisjoint(other) and early|other == crossing and len(early) == 768)
    print('checked windows',checked,'reverse check',len(crossing))
    print('classes',Counter((t,tag) for v,t,w,tag,r,theta in out))
    print('early',Counter((t,tag) for v,t,w,tag,r,theta in out if len(w)<=11))
    print('hidden',Counter((r,theta) for v,t,w,tag,r,theta in out if r<3 and r!=theta))
    print('distinct unexpected weights',len({theta for *_,theta in out if theta}))
    print('first unexpected weights', [str(x) for x in sorted({theta for *_,theta in out if theta})])
    require(Counter((t,tag) for v,t,w,tag,r,theta in out) ==
            {(1,'outside'):440,(2,'outside'):3622,(2,'constant'):6741,(2,'zero'):6741})
    return out


def opening(exe,v,k,n):
    a,h = next(ghosts(exe,[(v,5*k//3+n,2)]))
    require(first(a)[0] == k and first(h) == (5*k//3,3-int(a[k])),v)
    x = list(map(int,a[k:k+n]))
    y = list(map(int,h[5*k//3:5*k//3+n]))
    return x,y,[(p+q)%3 for p,q in zip(pw(x,5,n),frob(y,3,n))]


def block_checks(exe):
    # The first sign after the return is c, the second is -c.
    cases = ['11021','11022','110101102','110011021','111112021',
             '110011022','1102111','1210211222011']
    for v in cases:
        a,h = next(ghosts(exe,[(v,1800,2)]))
        k,alpha = first(a)
        x,y,D = opening(exe,v,k,k)
        expected = [(u-w)%3 for u,w in zip(pw(x,90,k),pw(y,54,k))]
        expected = mix(expected,prod(pw(x,84,k),pw(y,4,k),k),2*k//3,1)
        for i in (1,2):
            for c in (1,2):
                word = v+f'{i}0{c}{c}0{3-c}'
                A,H,actual = opening(exe,word,18*k,k)
                require(A[0] == c and actual == [(c*u)%3 for u in expected],word)
        for a0 in (1,2):
            b = 3-a0
            for c in (1,2):
                word = v+f'0{a0}{a0}0{b}{c}'
                n = (6 if c == b else 2)*k
                X,Y,_ = opening(exe,v,k,n)
                A,H,actual = opening(exe,word,18*k,n)
                expected2 = [(b*(u-w))%3 for u,w in zip(pw(X,90,n),pw(Y,54,n))]
                require(A[0] == b and actual == expected2,word)
    print('full return windows',8*len(cases))
    for n in range(3):
        v = '110101102'+'101102'*n
        k,j = 108*18**n,4*9**n
        x,y,D = opening(exe,v,k,j+1)
        require(not any(D[:j]) and D[j] == (-1)**n % 3,v)
        print('loop',v,k,j,F(9*j,k),D[j])
    # A separate Python implementation checks the seed and the first return.
    responses = run_path(str(Path(__file__).resolve().parents[1]/'ternary/pairs/ghost.py'))['responses']
    for n in range(2):
        v = '110101102'+'101102'*n
        k,j = 108*18**n,4*9**n
        a,z = list(responses(v,5*k//3+j))[-2:]
        h = [(w-u)%3 for u,w in zip(a,z)]
        x,y,D = opening(exe,v,k,j+1)
        require(not any(a[:k]) and not any(h[:5*k//3]) and a[k:k+j+1] == x and h[5*k//3:] == y)
    print('independent Python seed and first return passed')


def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument('tree',type=Path)
    cli.add_argument('ghost',type=Path)
    cli.add_argument('--jobs',type=int,default=1)
    cli.add_argument('--full',action='store_true')
    args = cli.parse_args()
    exe = args.ghost.resolve()
    tree_audit(args.tree,exe,args.jobs,args.full)
    block_checks(exe)


if __name__ == '__main__':
    main()
