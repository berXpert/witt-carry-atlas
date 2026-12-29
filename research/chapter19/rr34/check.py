"""RR34. Test the dual directly on the jets before comparing to RR33."""
from collections import Counter
import csv
from itertools import product
from pathlib import Path
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B check.py directory-of-cuts')
root = Path(__file__).resolve().parents[1]
rows = {tuple(map(int,line)) for line in (Path(sys.argv[1])/'45.txt').read_text().splitlines()}
assert len(rows)==708
F = range(3)
O = {(p[26],p[11],p[17],p[14],p[20]):p for p in rows if p[0]==1 and p[2] and p[21]==2 and p[26]}
assert len(O)==162


def certificate(sign,J,K,A,B,C):
    # (optional flag, q, R). H is a full plane at matching J,K.
    sites = [(0,q,r) for q,r in product(F,repeat=2)]+[(1,q,A) for q in F]+[(1,0,C)]
    points = {}
    for b,q,r in sites:
        p = O[(-sign if b else sign)%3,J,K,(B+q)%3,r]
        m = tuple(-a%3 for a in p)
        assert m in rows
        points[b,q,r] = ((1,)+p,(1,)+m)

    def part(f,eps=-1):
        return {s:2*(f(p)+eps*f(m))%3 for s,(p,m) in points.items()}

    def delta(f,q,r):
        return f[1,q,r]-f[0,q,r]

    def tests(f):
        u = delta(f,0,A)
        return ((delta(f,0,C)-u)*(C-A)%3,
                (delta(f,1,A)-u)*A%3,
                (f[0,1,1]-f[0,0,1]-f[0,1,0]+f[0,0,0])%3)

    def gen(p):
        x,t,s,w = p[1],p[21],p[22],p[27]
        D,E = w-sign*x,-s-x
        return x*t,x*t*t,t*D,t*E,t*t*D,t*t*E

    # Sum the even difference on the line to detect Q^2 G.
    even = part(lambda p:(p[15]-B*p[1])**2*gen(p)[2],1)
    assert sum(delta(even,q,A) for q in F)%3==-sign*A%3
    if not C:
        return
    assert A+C==3
    coeff = []
    for j in range(43):
        y = part(lambda p:p[j])
        h = y[0,0,0]
        Q,R = (y[0,1,0]-h)%3,(y[0,0,1]-h)%3
        P = delta(y,0,A)%3
        L = (h+P)%3
        assert all(y[b,q,r]==(h+P*b+Q*q+R*r)%3 for b,q,r in sites)
        assert tests(y)==(0,0,0)
        coeff.append((Q,L,P))
        predicted = [(P,0,Q),(0,0,0),(sign*L%3,sign*Q%3,0),
                     (0,0,0),(0,0,0),(0,0,0)]
        for k in range(6):
            assert tests(part(lambda p:p[j]*gen(p)[k]))==predicted[k]
    assert coeff[1]==(0,1,0) and coeff[15]==(1,B,0)


predicted = {}
for sign in (1,2):
    for J,K,A,B,C in product(F,repeat=5):
        if A==C:
            continue
        if A:
            certificate(sign,J,K,A,B,C)
        for i in F:
            size = 54+10+6*(A==0)+2*(C==0)
            predicted[sign,J,K,A,B,C,i] = size,int((A+C)%3==0)

seen = set()
with (root/'rr33/catalog.csv').open() as file:
    for row in csv.DictReader(file):
        if row['case']!='45':
            continue
        key = tuple(int(row[k]) for k in ('sign','J','K','A','B','C','small'))
        assert key not in seen and predicted[key][0]==int(row['size'])
        seen.add(key)
assert seen==set(predicted) and len(seen)==972
for (size,n),count in sorted(Counter(predicted.values()).items()):
    line = f'45 {size} relations '
    result, = [s for s in (root/'rr33/expected.txt').read_text().splitlines() if s.startswith(line)]
    assert n==int('3: 1' in result)
    print('parents',size,'minima',count,'new cubics',n)
