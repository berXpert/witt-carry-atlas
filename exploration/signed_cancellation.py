"""The signed 8m/15 collision. Use power_tree 12 7 and fast_suffix.

The optional --large executable is signed_ghost.cpp with a larger cutoff.
"""
from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from itertools import product
from pathlib import Path
import csv
import subprocess

from entry_sources import prod, pw, mix
from gap_counts import read_tree
from opposite_stems import ghosts, first, suffix
from overflow08 import require


def lead(a):
    return next(((i,c) for i,c in enumerate(a) if c),(len(a),0))


def coeff(a,start,n):
    require(len(a) >= start+n)
    return list(map(int,a[start:start+n]))


def signed(c):
    return -1 if c == 2 else c


def rows(exe,w,k,e,n):
    a,h = next(ghosts(exe,[(w,max(k,e)+n-1,2)]))
    require(first(a)[0] == k and first(h)[0] == e,w,first(a),first(h))
    return coeff(a,k,n),coeff(h,e,n)


def seed(exe,u,l):
    e = 17*l//9
    require(9*e == 17*l)
    a,h = rows(exe,u,l,e,3*l)
    z = mix(a,h,e-l,1)  # agrees with A(u00) in relative degrees < 2l
    R = mix(pw(h,9,l),pw(a,17,l),0,-1)
    return a,h,z,R


def check(exe,item):
    u,l,b = item
    a,h,z,R = seed(exe,u,l)
    e = 17*l//9
    m,k = 15*l,54*l
    v = u+'00'+str(3-b)+str(b)*3
    w = v+'0'+str(b)*2
    # The quantities x,y have orders 15l,18l respectively.
    x,y = rows(exe,v,m,18*l,9*l)
    require(y[0] == b and x[0] == 3-a[0],v)
    S = mix(x,y,3*l,1)
    Q = mix(pw(y,5,9*l),pw(S,6,9*l),0,-b)
    delta,sign = lead(Q)
    require(delta == 8*l and sign == b*a[0]*h[0]%3,v,delta,sign)
    A,H = rows(exe,w,k,90*l,27*l)
    require(A[0] == b and H[0] == 3-b,w)
    D = mix(pw(H,3,27*l),pw(A,5,27*l),0,1)
    J,c = lead(D)
    # z^243 R^3 + z^279 R through the strict 297l window,
    # with the common 294l removed. R itself has 17l stripped.
    z0 = z[:3*l]
    X = prod(pw(z0,243,3*l),pw(R+[0]*(2*l),3,3*l),3*l)
    Y = prod(pw(z0,279,l),R,l)
    expected = mix(X,Y,2*l,1)
    require(not any(D[:24*l]) and D[24*l:] == [b*t%3 for t in expected],w,J)
    r,s = lead(R)
    require(r < l and J == 24*l+3*r and c == b*a[0]*s%3,w,J,r)
    require((J>24*l) == (sign==b) == (a[0]==h[0]),w)
    return dict(u=u,l=l,alpha=signed(a[0]),eta=signed(h[0]),v=v,m=m,
                beta=signed(b),delta=delta,Q_sign=signed(sign),w=w,k=k,
                r=r,J=J,D_sign=signed(c),rho=str(Fraction(9*J,k)),
                predicted_t=39*k+J,barrier=48*k)


def seeds(d):
    for u,l in d.items():
        if len(u)<=11 and u.endswith(('1','2')) and 9*min(d[u+'1'],d[u+'2'])==17*l:
            yield u,l


def scaled(exe,row):
    u,l = row
    a,h,z,R = seed(exe,u,l)
    r,s = lead(R)
    require(27*r < 7*l and r>0,u)
    for i,c in product('12',repeat=2):
        v = u+i+c
        A,H,_,RR = seed(exe,v,3*l)
        require((A[0],H[0])==(a[0],h[0]) and lead(RR)==(3*r,s),v)
    for t,j in product('12',repeat=2):
        v = u+'0'+t+t+'0'+t+j
        n = 18*l
        A,H = rows(exe,v,n,34*l,9*r+1)
        RR = mix(pw(H,9,9*r+1),pw(A,17,9*r+1),0,-1)
        require(A[0]==H[0]==3-int(t) and lead(RR)==(9*r,int(t)*a[0]*s%3),v)
    return 8


def extended(exe,d):
    summary = Counter()
    examples = {}
    for p,M in d.items():
        if len(p)>11 or not p.endswith(('1','2')):
            continue
        e = min(d[p+'1'],d[p+'2'])
        if 17*e != 18*M:
            continue
        x,y = rows(exe,p,M,e,e)
        b = y[0]
        u = p+'0'+str(3-b)*2
        l = 3*e
        a,h,_,R = seed(exe,u,l)
        r,s = lead(R)
        require(a[0]==h[0]==b and 3*r < 2*l,u)
        ratio = Fraction(r,l)
        summary[ratio] += 1
        if ratio not in examples or (l,len(u),u)<(examples[ratio][1],len(examples[ratio][0]),examples[ratio][0]):
            examples[ratio] = u,l
    return summary,[(*v,2) for r,v in sorted(examples.items()) if 117*v[1] <= 65536]


def large(exe):
    w = '10202111021001222022'
    for b in (1,2):
        word = suffix(w,b)
        out = subprocess.check_output([exe,word,'460161'],text=True)
        table = [tuple(map(int,line.split())) for line in out.splitlines()]
        require(table[-1] == (29,460161,-1),word,table[-1])
        print('direct suffix',word,table[-1],flush=True)


def main():
    cli=ArgumentParser(description=__doc__)
    cli.add_argument('tree',type=Path)
    cli.add_argument('ghost',type=Path)
    cli.add_argument('--jobs',type=int,default=1)
    cli.add_argument('--csv',type=Path)
    cli.add_argument('--large',type=Path)
    args=cli.parse_args()
    d=read_tree(args.tree)
    exe=args.ghost.resolve()
    require(all(2*d[v+'0']<3*k for v,k in d.items() if len(v)<11 and v.endswith(('1','2'))))
    starts=list(seeds(d))
    require(len(starts)==8)
    todo=[(v,k,b) for v,k in starts for b in (1,2)]
    with ThreadPoolExecutor(args.jobs) as pool:
        cases=list(pool.map(lambda q:check(exe,q),todo))
        print('short seeds',Counter((r['J'],r['rho']) for r in cases),flush=True)
        require(Counter(r['J'] for r in cases)=={5184:8,5265:8})
        summary,more=extended(exe,d)
        print('longer construction',summary,flush=True)
        require(len(summary)==6 and sum(summary.values())==48)
        more=[q for q in more if q not in todo]
        require(len(more)==2)
        extra=list(pool.map(lambda q:check(exe,q),more))
        print('additional direct tests',[(row['u'],row['rho']) for row in extra],flush=True)
        n=sum(pool.map(lambda s:scaled(exe,s),[(u,l) for u,l in starts if seed(exe,u,l)[3][0]==0]))
        require(n==32)
        print('unit pairs and six-digit returns',n,flush=True)
    if args.csv:
        with args.csv.open('w',newline='') as f:
            out=csv.DictWriter(f,list(cases[0]),lineterminator='\n')
            out.writeheader()
            out.writerows(cases+extra)
    if args.large:
        large(args.large.resolve())


if __name__=='__main__':
    main()
