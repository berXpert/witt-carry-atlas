"""RR27. Classify b displacements above each RR26 minimum admitting lines."""
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B check.py path/to/51.txt')
ops = run_path(str(Path(__file__).resolve().parents[2]/'rr26/review/check.py'))
load,chart,filtration,orthogonal,insert,multiply,dot = (
    ops[k] for k in ('load','small_chart','filtration','orthogonal','insert','multiply','dot'))
R = load(sys.argv[1],720)
O,E,M = ([p for p in R if chart(p)==c] for c in 'OEM')
base = [p for p in M if p[0]!=p[23] and (p[37]+p[14]+p[45])%3==0]
assert len(O)==324 and len(base)==12


def supported(B,n):
    return [v for i,v in B.items() if i<n]


def stage(U,rest,d,expected):
    # All of O is granted. Low bits correspond to U.
    n = len(U)
    C,K = list(filtration(U+rest+O,d))[d]
    assert len(supported(C,n))==n
    prev,_ = list(filtration(U,d-1))[d-1]
    equations = {}
    for h in orthogonal(K,n):
        for f in prev.values():
            insert(equations,multiply(h,f))
    # Supported degree-one grid readings satisfy the constraints.
    _,L = list(filtration(U+rest+O,1))[1]
    linear = supported(L,n)
    assert all(not dot(*b,*e) for b in linear for e in equations.values())
    dims = n,len(supported(K,n)),len(prev),len(equations),len(linear)
    assert dims==expected,dims
    return equations,linear


# On the residual sites used here, V3 vanishes. The grid equations
# give s+x = (s-x)+2(V3+x) and the last pair sums to zero on G.
assert all(p[29]==0 for p in O+E+M)
assert all((p[0]+p[23])%3==(p[22]+p[45])%3==0 for p in O)
assert all((p[0]+p[23])%3==0 and (p[22]+p[45])%3!=0 for p in base)
assert all((p[0]+p[23])%3!=0 and (p[22]+p[45])%3==0 for p in E)
assert all((p[37]+p[14]-p[45])%3!=0 for p in base)

count = 0
for p in M:
    if p[0]!=1 or p[23]!=1 or (p[37]-p[14]-p[45])%3==0:
        continue
    pair = [p,tuple(-t%3 for t in p)]
    c = (2*p[14]-p[37]-p[45])%3
    equal = [q for q in E if (2*q[14]-q[37]-c*q[0])%3==0]
    assert len(equal)==8 and pair[1] in M
    eq4,L4 = stage(base+equal+pair,[],4,(22,21,21,11,2))
    eq3,L3 = stage(equal+pair,base,3,(10,9,9,7,1))
    eq2,L2 = stage(pair,base+equal,2,(2,1,2,2,0))
    # The first two constraint spaces each act on a single block.
    for n,eq,L in ((12,eq4,L4),(8,eq3,L3)):
        mask = (1<<n)-1
        assert all((a|b)<=mask for a,b in eq.values())
        assert any((a|b)&mask for a,b in L)
    count += 1
assert count==9
print('eligible E and M patterns',count)
print('degrees 4 3 2, successive displacement constraints',len(eq4),len(eq3),len(eq2))
print('free trits',len(L4),'displacements per parent set',3**len(L4))
print('minimum sets',count*2*162*3**len(L4))
