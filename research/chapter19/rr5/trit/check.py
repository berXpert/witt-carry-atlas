"""RR5. Four thirteen-unit silent histories only. Supply fast_suffix."""
from itertools import product
from pathlib import Path
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError("enable assertions")

AEND, BEND, HEND = 2214, 3672, 10962


def mul(a,b):
    out = {}
    for i,u in a.items():
        for j,v in b.items():
            if i+j<=HEND:
                out[i+j] = (out.get(i+j,0)+u*v)%3
    return {i:c for i,c in out.items() if c}


def add(*terms):
    out = {}
    for scale,a in terms:
        for i,v in a.items():
            out[i] = (out.get(i,0)+scale*v)%3
    return {i:c for i,c in out.items() if c}


def raw_head(A,B,x):
    g = add((x,A),(x,B))
    E = add((x,B),(-1,mul(A,A)))
    g2 = mul(g,g)
    g5 = mul(mul(g2,g2),g)
    H = add((1,mul(g5,g2)),(1,mul(g5,E)),(1,mul(mul(E,E),E)))
    assert list(H)==[HEND]
    return H[HEND]


def valuation_power(i):
    q = 1
    while i%3==0:
        i //= 3
        q *= 3
    return q


def substitute(P,end,delta,coeffs):
    # Frobenius scales increments by q. Check that no coefficient past
    # the fourth of the principal unit can enter either truncated jet.
    out = {}
    for i,v in P.items():
        q = valuation_power(i)
        width = (end-i)//q
        assert width<=4
        row = [v*pow(delta,i,3)%3]+[0]*width
        if width:
            for _ in range((i//q)%9):
                row = [sum(row[j-l]*coeffs[l] for l in range(j+1))%3
                       for j in range(width+1)]
        for j,w in enumerate(row):
            out[i+q*j] = (out.get(i+q*j,0)+w)%3
    return {i:v for i,v in out.items() if v}


def first(pair,end):
    return next(i for i in range(end+1) if pair[0].get(i,0)!=pair[1].get(i,0))


def test(w,x,A,B):
    h = raw_head(A,B,x)
    assert A.get(AEND,0)==int(w[6])-1
    assert h==x*(1+A.get(AEND,0))%3==(x-1-x*B.get(BEND,0))%3
    print(w,x,A.get(2196,0),A.get(AEND,0),B.get(BEND,0),h)
    images = set()
    for delta,(a,b,c,d) in product((1,2),product(range(3),repeat=4)):
        coeffs = (1,a,b,c,d)
        U = substitute(A,AEND,delta,coeffs)
        V = substitute(B,BEND,delta,coeffs)
        u,v = U.get(AEND,0),V.get(BEND,0)
        assert x*(v-u-U.get(2196,0))%3==h
        assert (U.get(2196,0)-A.get(2196,0))%3==x*(2*b+a*a)%3
        if delta==1 and a==c==0:
            images.add((u,v))
            if b==0:
                for old,new,end in ((A,U,AEND),(B,V,BEND)):
                    assert add((1,new),(-1,old))==({end:2*x*d%3} if d else {})
    assert len(images)==9


def support(x):
    return {i:int(v) for i,v in enumerate(x) if int(v)}


root = Path(__file__).resolve().parents[2]
rows = (root/'rr4/ghost/rows.txt').read_text().splitlines()
silent = [line.split()[0] for line in rows if int(line.split()[-1])>=10935]
assert len(silent)==4
requests = ''.join(f'{w} {BEND} 2\n' for w in silent)
raw = check_output([sys.argv[1]],input=requests,text=True).splitlines()
assert len(raw)==4
groups = {1:[],2:[]}
for w,line in zip(silent,raw):
    a,b = line.split()
    assert len(a)==len(b)==BEND+1
    A,B = support(a[:AEND+1]),support(b)
    assert min(A)==1458 and min(B)==2916 and A[1458]==B[2916]
    groups[A[1458]].append((w,A,B))

print('word x A2196 A2214 B3672 H10962')
for x,items in groups.items():
    words,As,Bs = zip(*sorted(items))
    assert len(words)==2 and first(As,AEND)==AEND and first(Bs,BEND)==BEND
    for w,A,B in sorted(items):
        assert set(A)<={1458,2106,2178,2196,2205,AEND}
        assert set(B)<={2916,3402,3618,3636,3654,3663,BEND}
        assert A[2178]==B[3618]==B[3636]==x
        assert A.get(2196,0)==B.get(3654,0)==(-1-x)%3
        assert A[2205]==B[3663]
        test(w,x,A,B)
print('162 substitutions per word, nine head pairs per word under tangent changes')
