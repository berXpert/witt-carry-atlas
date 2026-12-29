"""RR36. A triangular grid lift checked against all RR33 presentations."""
from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise SystemExit('enable assertions')
root = Path(__file__).resolve().parents[1]
log = StringIO()
with redirect_stdout(log):
    old = run_path(str(root/'rr35/check.py'))
assert log.getvalue()==(root/'rr35/expected.txt').read_text()
log = StringIO()
with redirect_stdout(log):
    geometry = run_path(str(root/'rr35/bounds/check.py'))
assert log.getvalue()==(root/'rr35/bounds/expected.txt').read_text()
insert,add = old['insert'],old['add']


def lift(p,sig,J,K,B,i,u):
    # Z, followed by two blocks of 21 in increasing offset order.
    z,*jets = p
    a,b = jets[:21],jets[21:]
    U,V = a.copy(),b.copy()
    E,o = -a[0]-b[0],-a[8]
    d = (u-1)*E
    r = (u-1)*(E+a[1])
    U[0] += d
    V[0] += d
    U[1] *= u
    V[1] -= r
    U[2] += d
    V[2] *= u
    V[3] += r
    U[4] += r
    V[4] += r
    for k,c in ((5,sig),(6,u),(7,sig)):
        U[k] *= c
        V[k] *= c
    # From offset 9 use U and the aligned sum as coordinates.
    m9 = a[8]+b[8]
    V[8] += (u-1)*m9
    U[11] -= J*o
    U[14] = u*(a[14]-B*o+i*E)
    U[17] -= K*o
    U[20] *= u
    for k in (11,14,17,20):
        V[k] += a[k]-U[k]
    V[11] += (sig-1)*(a[11]+b[11])
    V[14] -= (u-1)*(m9-a[1])+i*(E+a[1])
    return tuple(y%3 for y in [z]+U+V)


axes = [tuple(int(j==k) for j in range(43)) for k in range(43)]


def grid(p):
    # Linear equations, then the two sign forms.
    z,*jets = p
    a,b = jets[:21],jets[21:]
    x = a[0]
    eq = [a[1]+x,a[2]-x,a[3],a[4],b[0]-x,b[1],b[2]-x,b[3],b[4],b[5],b[6]+x]
    rhs = {8:x,11:-b[7],14:-b[8]-x,17:-b[9],20:-b[10]}
    eq.extend(a[k]+b[k]-rhs.get(k,0) for k in range(6,21))
    return [y%3 for y in eq+[x,a[5]-b[7]]]


def forms(columns):
    return [{j:a for j,a in enumerate(row) if a} for row in zip(*columns)]


grid_rows = forms(map(grid,axes))
ideal = {}
for row in grid_rows[:-2]:
    assert insert(ideal,row.copy())
assert len(ideal)==26


def check_grid(columns,sig,u):
    assert columns[0]==axes[0] and all(not col[0] for col in columns[1:])
    for k in range(1,22):
        a,b = columns[k],columns[k+21]
        assert all(not col[j] and not col[j+21] for col in (a,b) for j in range(1,k))
        assert (a[k]*b[k+21]-a[k+21]*b[k])%3
    pulled = forms(map(grid,columns))
    for row in pulled[:-2]:
        assert not insert(ideal,row)
    for k,c in ((-2,u),(-1,sig)):
        for j,v in grid_rows[k].items():
            add(pulled[k],j,-v*c)
        assert not insert(ideal,pulled[k])


def quadratics(table):
    basis = {}
    for d,terms in old['tables'][table]:
        if d==2:
            row = {}
            for c,t in terms:
                add(row,t,c)
            assert insert(basis,row)
    return basis


counts = Counter()
for row in old['data']:
    sig,J,K,A,B,C,i,n = (int(row[k]) for k in ('sign','J','K','A','B','C','small','table'))
    u = A or C
    cols = [lift(axis,sig,J,K,B,i,u) for axis in axes]
    check_grid(cols,sig,u)
    # Compare restrictions, converting between Z-last and Z-first.
    for p in geometry['sites'](sig,J,K,A,B,C,i):
        y = geometry['change'](p,sig,J,K,B,i,u)
        assert lift(p[-1:]+p[:-1],sig,J,K,B,i,u)==y[-1:]+y[:-1]
    # Pullbacks of each variable differ by an annihilator of the source.
    earlier = old['sub'](sig,J,K,B,i,u,1)
    basis = quadratics(n)
    for j,diff in enumerate(forms(cols)):
        for k,v in earlier[j].items():
            add(diff,k,-v)
        for g in range(43,49):
            assert not insert(basis,{(k,g):v for k,v in diff.items()})
    counts[int(row['size'])] += 1

assert counts=={64:324,66:324,70:324}
for size,n in sorted(counts.items()):
    print(size,'lifts',n,'sites',184*n,'invertible jet blocks',21*n,'annihilator checks',43*6*n)
