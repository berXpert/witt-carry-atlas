"""RR6 independent check. Fresh ghosts on all 56 silent histories."""
from collections import defaultdict
from itertools import product
from pathlib import Path
from runpy import run_path
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError("enable assertions")

ROOT = Path(__file__).resolve().parents[3]
A0,B0,CAP = 6561,10935,32856


def add(*terms):
    out = defaultdict(int)
    for c,P in terms:
        for i,v in P.items():
            if i<=CAP:
                out[i] += c*v
    return {i:v%3 for i,v in out.items() if v%3}


def mul(P,Q):
    out = defaultdict(int)
    for i,v in P.items():
        for j,w in Q.items():
            if i+j<=CAP:
                out[i+j] += v*w
    return {i:v%3 for i,v in out.items() if v%3}


def graph(A,B,s):
    g = add((s,A),(s,B))
    E = add((s,B),(-1,mul(A,A)))
    g2 = mul(g,g)
    g5 = mul(mul(g2,g2),g)
    H = add((1,mul(g5,g2)),(1,mul(g5,E)),(1,mul(mul(E,E),E)))
    h = min(H)
    return h,H[h]


def truncate(P,end):
    return {i:v for i,v in P.items() if i<=end}


def substitute(P,end,delta,unit):
    # f=delta*t*unit. Coefficients omitted from unit are zero.
    out = defaultdict(int)
    for i,v in truncate(P,end).items():
        q = 1
        while i%(3*q)==0:
            q *= 3
        width = (end-i)//q
        mod = 1
        while mod<=width:
            mod *= 3
        row = [v*pow(delta,i,3)%3]+[0]*width
        for _ in range((i//q)%mod):
            row = [sum(row[j-k]*unit[k] for k in range(min(j+1,len(unit))))%3
                   for j in range(width+1)]
        for j,w in enumerate(row):
            out[i+j*q] += w
    return {i:v%3 for i,v in out.items() if v%3}


def decode(V):
    # On the 56-word promise, derive the branch and signs from B alone.
    s = V[8748]
    if not V.get(B0-27):
        return (32814 if V.get(B0-729) else 32808),1
    x = -V[B0-729]%3
    if V.get(B0):
        return 32805,-x*V[B0]%3
    q = V[B0+51]
    K = (V.get(B0+57,0)-s*q*V.get(B0+27,0))%3
    return (32832,-x*s*q*K%3) if K else (32856,-x*s%3)


def test(w,x,s,A,B,h,L):
    assert min(A)==4374 and min(B)==8748 and A[4374]==x and B[8748]==s
    assert graph(A,B,s)==(h,L)
    if h in (32832,32856):
        assert {i-A0 for i in A if i<=A0+27}<={-2187,-243,-27,27}
        assert {i-B0 for i in B}<={-2187,-729,-81,-27,27,51,54,57}
        assert A[A0-27]==x and B[B0-27]==s
    for delta,(a,b,c) in product((1,2),product(range(3),repeat=3)):
        unit = (1,a,b,c)
        U = substitute(A,A0+27,delta,unit)
        V = substitute(B,B0+57,delta,unit)
        transformed = h,L*pow(delta,h,3)%3
        assert decode(V)==transformed
        if V.get(B0-27):
            assert U.get(A0,0)==delta*A.get(A0,0)%3
            assert V.get(B0,0)==delta*B.get(B0,0)%3
            D = (V.get(B0+27,0)-s*x*U.get(A0+27,0))%3
            if U.get(A0):
                assert transformed==(32805,-x*V[B0]%3)
            elif D:
                assert transformed==(32832,x*D%3)
            else:
                assert transformed==(32856,-x*s%3)
        else:
            assert transformed==((32814 if V.get(B0-729) else 32808),1)


def census():
    support = run_path(str(ROOT/'chapter18/support/check.py'))
    planned = {w for w,a,b in support['histories'](7)
               if b[0] and support['first'](a,b) is None}
    records = [line.split() for line in (ROOT/'chapter19/rr5/ghost/rows.txt').read_text().splitlines()
               if int(line.split()[4])>=32805]
    assert len(records)==len(planned)==56 and {r[0] for r in records}==planned
    requests = ''.join(f'{r[0]} {B0+57} 2\n' for r in records)
    lines = check_output([sys.argv[1]],input=requests,text=True).splitlines()
    assert len(lines)==56
    mixed = defaultdict(list)
    for (w,x,s,p,h,L),line in zip(records,lines):
        x,s,h,L = map(int,(x,s,h,L))
        a,b = line.split()
        assert len(a)==len(b)==B0+58
        A = {i:int(v) for i,v in enumerate(a[:A0+163]) if int(v)}
        B = {i:int(v) for i,v in enumerate(b) if int(v)}
        test(w,x,s,A,B,h,L)
        if B.get(B0-27):
            mixed[x,s].append((w,h,L,A,B))
    return mixed


mixed = census()
print('56 sparse and ghost histories checked, 54 parameter choices per history')
for (x,s),words in sorted(mixed.items()):
    assert len(words)==(12 if x==s else 10)
    print('sector',x,s,'histories',len(words))
    w,h,L,A,B = min(row for row in words if row[1]==32856)
    for a,b,F in [(162,26,(1,0,0,0,0,0,2,1)),(26,56,(1,0,1,1))]:
        U = substitute(A,A0+a,1,F)
        V = substitute(B,B0+b,1,F)
        other = min(v for v,h2,L2,A2,B2 in words
                    if h2==32832 and L2!=L and U==truncate(A2,A0+a) and V==truncate(B2,B0+b))
        print('offsets',a,b,'transformed',w,'equals',other)
