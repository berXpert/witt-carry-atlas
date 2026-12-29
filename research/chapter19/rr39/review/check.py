"""RR39. Regenerate joint 57 from integer ghosts, without the forecast."""
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from pathlib import Path
from runpy import run_path
from subprocess import check_output
import sys

if not __debug__ or len(sys.argv)!=3:
    raise SystemExit('usage: python3 -B check.py ghost output-directory')

root = Path(__file__).resolve().parents[2]
prior = run_path(str(root/'rr25/review/check.py'))
compress, parent = prior['compress'], prior['parent']
off = (*prior['OFF'],57)
pos = [(origin,j) for origin in (6561,10935) for j in off]
m = len(off)
first = prior['FIRST']
assert off[first]==21 and m==25


def raw(row):
    word,x,s,_,h,c = row.split()
    text = check_output([sys.argv[1]],input=f'{word} 10992 2\n',text=True)
    a,b = [list(map(int,z)) for z in text.split()]
    assert len(a)==len(b)==10993
    for series,o in ((a,6561),(b,10935)):
        assert all(not t or i-o in off for i,t in enumerate(series[:o+58]))
    p = tuple(series[o+j] for series,o in ((a,6561),(b,10935)) for j in off)
    assert (p[0],p[m])==(int(x),int(s))
    return p,int(h),int(c)


@lru_cache(None)
def action(k,c):
    # Coefficients of (t+c t^(k+1))^n at absolute degrees n+kr.
    out = []
    for i,(o,j) in enumerate(pos):
        b = 1
        for r in range(1,(57-j)//k+1):
            b = b*(o+j+1-r)//r
            a = b*pow(c,r,3)%3
            if a:
                out.append((i,pos.index((o,j+r*k)),a))
    return out


def move(p,k,c):
    q = bytearray(p)
    for i,j,a in action(k,c):
        q[j] = (q[j]+p[i]*a)%3
    return bytes(q)


def step(states,k):
    out = states.copy()
    for p,n in states.items():
        for c in (1,2):
            out[move(p,k,c)] += n
    assert sum(out.values())==3*sum(states.values())
    return out


def census():
    lines = [r for r in (root/'rr5/ghost/rows.txt').read_text().splitlines()
             if int(r.split()[4])>=32805]
    assert len(lines)==56
    states = Counter()
    with ThreadPoolExecutor(6) as pool:
        for p,h,c in pool.map(raw,lines):
            for e in (1,2):
                q = bytes(t*pow(e,o+j,3)%3 for t,(o,j) in zip(p,pos))
                states[q+bytes([h-32805,c*pow(e,h,3)%3])] += 1
    for k in range(1,6):
        states = step(states,k)
    G,R = Counter(),Counter()
    for p,n in states.items():
        if p[-2]==3:
            assert p[m+6]
            G[compress(p,m)] += n
        else:
            R[p] += n
    for k in range(6,19):
        pivot = m+off.index(3+3*k)
        for c in (1,2):
            # The nonzero V3 pivot controls this tail trit. Higher V
            # coordinates do not enter any earlier pivot.
            assert [(i,j,a) for i,j,a in action(k,c) if m<=j<=pivot]==[(m+6,pivot,c)]
            assert all(compress(move(p,k,c),m)==p for p in G)
            for i in range(first,m):
                v = bytearray(2*m)
                v[i],v[m+i] = 2,1
                assert not any(compress(move(v,k,c),m))
        R = step(R,k)
    return G,R


def project(G,R):
    old_grid = Counter()
    sums = Counter()
    for p,n in G.items():
        q = parent(p,m)
        assert q not in old_grid and not p[2*m-1]
        old_grid[q] = n
        sums[p[m-1]] += 3**(m-1-first)
    print('grid parent counts by appended sum',sorted(sums.items()))
    fibers = defaultdict(dict)
    for p,n in R.items():
        fibers[parent(p,m)][p[m-1],p[2*m-1]] = n
    old_residual = Counter()
    shapes = Counter()
    for q,children in fibers.items():
        n = sum(children.values())
        assert n%3==0
        old_residual[q] = n//3
        branch = 'equal' if q[0]==q[m-1] else 'opposite'
        shapes[q[-2]+32805,branch,tuple(sorted(children)),len(set(children.values()))] += 1
    for (h,branch,shape,weights),n in sorted(shapes.items()):
        print('residual group',h,branch,shape,'distinct weights',weights,'parents',n)
    assert (old_grid,old_residual)==prior['census']()
    print('RR25 all labeled multiplicities matched')
    return old_grid,old_residual


def main():
    Path(sys.argv[2]).mkdir(parents=True,exist_ok=True)
    G,R = census()
    P,Q = project(G,R)
    # RR25's evaluator takes the width explicitly. It writes the sorted
    # residual keys, then tests direct ranks on the Newton lower set.
    prior['evaluate'](G,R,m)
    prior['evaluate'](P,Q,m-1)


if __name__=='__main__':
    main()
