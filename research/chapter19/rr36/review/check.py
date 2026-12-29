"""RR36. Audit the actual grid and test the original RR35 ambient maps."""
from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from pathlib import Path
from runpy import run_path
import csv
import sys

if not __debug__ or len(sys.argv) not in (2,3):
    raise SystemExit('usage: python3 -B check.py cuts [ghost]')
root = Path(__file__).resolve().parents[2]
trits = range(3)


def grid(x,d,v,z):
    # Linear parametrization of the span, including non-site axes.
    V = [x,0,x,0,0,0,-x,*v]
    U = [x,-x,x,0,0,d+V[7],x]+[-t for t in v]
    for j,c in ((8,x),(11,-V[7]),(14,-V[8]-x),(17,-V[9]),(20,-V[10])):
        U[j] += c
    return tuple(t%3 for t in U+V+[z])


def parameters(p):
    return p[0],(p[5]-p[28])%3,p[28:42],p[42]


# Compare the parametrization with every compressed ghost base. The RR25
# tail certificate gives free opposite pairs in the remaining V slots.
if len(sys.argv)==3:
    ghost = sys.argv.pop()
    sys.argv[1],cuts = ghost,sys.argv[1]
    audit = run_path(str(root/'rr25/review/check.py'))
    G,_ = audit['census']()
    sys.argv[1] = cuts
    raw = {tuple(p[:21]+p[24:45]) for p in G}
    predicted = {grid(x,d,v+(0,)*9,1)[:-1] for x,d in product((1,2),repeat=2)
                 for v in product(trits,repeat=5)}
    assert len(raw)==972 and raw==predicted

# Use the literal original implementation rather than a new lift.
log = StringIO()
with redirect_stdout(log):
    original = run_path(str(root/'rr35/bounds/check.py'))
assert log.getvalue()==(root/'rr35/bounds/expected.txt').read_text()
change,sites = original['change'],original['sites']
ops = original['ops']
insert,pack = ops['insert'],ops['pack']
axes = [grid(a[0],a[1],a[2:16],a[16]) for a in
        (tuple(int(k==j) for k in range(17)) for j in range(17))]
signed = [tuple(int(k==j)*c for k in range(17)) for j in (0,1) for c in (1,2)]


def status(params):
    moved = [change(p,*params) for p in axes]
    if any(grid(*parameters(p))!=p for p in moved):
        return 'linear failure'
    for j in (0,1):
        if tuple(parameters(p)[j] for p in moved) not in signed:
            return 'sign failure'
    return 'preserved'


def restriction(W):
    # Compute grid-linear readings and the two sign images on W.
    cols = [pack(col) for col in zip(*W)]
    L = {}
    for col in zip(*(ops['restrictions'](p[:-1])[:-1] for p in W)):
        insert(L,pack(col))
    assert len(L)==3
    x,s,w = (cols[j] for j in (0,21,26))
    B = {}
    for col in (x,s,w):
        assert insert(B,col) and not insert(L,col)
    delta = pack((p[5]-p[28])%3 for p in W)
    assert delta==cols[5] and insert(L,delta) and insert(L,cols[-1])
    for col in cols:
        insert(L,col)
    assert len(L)==10


counts = Counter()
with (root/'rr33/catalog.csv').open() as f:
    for row in csv.DictReader(f):
        if row['case']!='45':
            continue
        sig,J,K,A,B,C,i = (int(row[k]) for k in ('sign','J','K','A','B','C','small'))
        u = A or C
        outcome = status((sig,J,K,B,i,u))
        assert outcome==('linear failure' if u!=1 or i else
                         'sign failure' if sig!=1 else 'preserved')
        counts[int(row['size']),outcome] += 1
        restriction(sites(sig,J,K,A,B,C,i))
assert sum(counts.values())==972
print('grid size',4*3**14,'span',len(axes),'grid linear equations',43-len(axes))
print('support rank 10, restricted grid-linear rank 3, new sign rank 1')
for n in (64,66,70):
    print(n,*(f'{s} {counts[n,s]}' for s in ('linear failure','sign failure','preserved')))
