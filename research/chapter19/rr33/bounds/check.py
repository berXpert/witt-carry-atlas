"""RR33. Full jet actions on the compulsory half and unshifted extensions."""
from collections import Counter
from itertools import product
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B check.py directory-of-cuts')
root = Path(__file__).resolve().parents[2]
ops = run_path(str(root/'rr28/ops.py'))
load,chart,filtration,insert,pack,mul,plus = (
    ops[k] for k in ('load','small_chart','filtration','insert','pack','multiply','plus'))


def check(c):
    m = 6+c//3
    n = 2*m+1
    J = list(range(11,m,3))
    k = len(J)-1
    assert J[-1]==m-1 and J[1]==14
    R = load(Path(sys.argv[1])/f'{c}.txt',276 if c==36 else 708)
    O,E,M = ([p for p in R if chart(p)==tag] for tag in 'OEM')
    if c==45:
        E = sorted(p[:20]+(0,)+p[21:-1]+(0,) for p in E)
    assert all(not p[m-1] for p in E+M)
    masks = (root/'rr29/review/common.txt').read_text().splitlines()
    small = [[(E+M)[int(i)] for i in line.split()] for line in masks]
    assert len(small)==21
    totals = Counter()
    for sign in (1,2):
        H = [p for p in O if p[m+5]==sign*p[0]%3]
        P = [p for p in O if p not in H]
        pts = P+E+M+H
        h = len(pts)-len(H)
        index = {p:i for i,p in enumerate(pts)}
        box = set(product((1,2),*([range(3)]*(k+1))))
        assert len(H)==len(box) and {(p[0],*(p[i] for i in J)) for p in H}==box

        def col(f):
            return pack(f(p)%3 for p in reversed(pts))

        jets = [col(lambda p:p[i]) for i in range(2*m)]
        y = [jets[i] for i in range(2*m) if i%m not in J]
        y.extend(plus(jets[i],jets[m+i]) for i in J)
        assert len(y)==n-k-2
        x,w,a,v = jets[0],jets[m+5],jets[m-1][::-1],jets[14]
        for half in (H,P):
            mask = sum(1<<index[p] for p in half)
            for r,s in y:
                assert bin(mask & (mul(x,(r,s))[0])).count('1') in (0,len(half))
                assert bin(mask & (mul(x,(r,s))[1])).count('1') in (0,len(half))

        e,f = mul(x,a),mul(x,mul(a,a))
        g = mul(a,plus(w,x[::-1] if sign==1 else x))
        assert mul(a,e)==f
        # Linear relations on P (and on the entire unshifted module).
        eqs = [e,mul(a,f)]+[mul(z,t) for z in y for t in (e,f)]
        cyclic = [g,mul(a,g)]+[mul(z,g) for z in y]
        cyclic.extend(mul(jets[i],g) for i in J[:-1] if i!=14)
        assert len(eqs)+1==2*n-(2*k+1) and len(cyclic)==n-1

        # Reduce first on H. Any low-pivot rows vanish on H.
        C = list(filtration(pts,2))[2][0]
        high = {i:t for i,t in C.items() if i>=h}
        low = [t for i,t in C.items() if i<h]

        def remainder(t):
            rows = high.copy()
            z = insert(rows,t)
            assert not z or not ((z[0]|z[1])>>h)
            return z or (0,0)

        rem = [remainder(t) for t in eqs+cyclic]
        assert len(high)==len(H)-sum(1 for powers in product(range(2),*([range(3)]*(k+1)))
                                   if sum(powers)>2)
        # Normal words on H are independent after reduction modulo C_d.
        layers = list(filtration(H))
        for d,(A,B) in enumerate(layers):
            span = A.copy()
            for powers in product(range(3),repeat=k):
                for gen,degree in ((e,1),(f,1),(f,2)):
                    if degree+sum(powers)!=d:
                        continue
                    t = gen
                    for i,r in zip(J,powers):
                        for _ in range(r):
                            t = mul(t,jets[i])
                    assert insert(span,(t[0]>>h,t[1]>>h))
        seen = set()
        for coeff in product(range(3),repeat=k):
            extras = [p for p in P if all(p[i]==b*p[0]%3 for i,b in zip([j for j in J if j!=14],coeff))]
            assert len(extras)==6
            split = int(bool(coeff[-1]))
            for sel in small:
                mask = sum(1<<index[p] for p in extras+sel)
                assert mask not in seen
                seen.add(mask)
                rows = {}
                for r,s in low:
                    insert(rows,(r&mask,s&mask))
                assert all(not insert(rows,(r&mask,s&mask)) for r,s in rem)
                t = mul(v,g)
                assert bool(insert(rows,(t[0]&mask,t[1]&mask)))==bool(split)
                totals[split] += 1
    for split,count in sorted(totals.items()):
        linear = 2*n-2*k-1+split*(n-1)
        print(c,'unshifted','split',split,'supports',count,'ring variables',n,
              'minimal relations in degrees 2 and 4',linear,2*k+split)


check(36)
check(45)
