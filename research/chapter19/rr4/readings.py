"""Direct interpolation on RR4 ghost points; compare with propagated ranks."""
from collections import defaultdict
from itertools import combinations_with_replacement
from pathlib import Path
import sys

import numpy as np
from moments import predict


def blocks(fibers):
    # Transitive closure of the relation "occurs in the same fiber".
    parts = []
    for labels in fibers.values():
        merged = set(labels)
        for b in parts.copy():
            if merged & b:
                merged.update(b)
                parts.remove(b)
        parts.append(merged)
    return sorted(map(sorted,parts))


def rref(rows):
    a = rows.copy()
    rank = 0
    for col in range(a.shape[1]):
        nz = np.flatnonzero(a[rank:,col])
        if len(nz):
            j = rank+nz[0]
            v = a[j]*a[j,col]%3
            a = (a-a[:,col,None]*v)%3
            a[j] = a[rank]
            a[rank] = v
            rank += 1
    return a[:rank]


def solve(pts,profile,targets):
    # Invert a graded basis of reduced monomials over F3. Products of
    # int32 matrices have inner dimension at most 352 and entries 0,1,2.
    n = len(pts[0])
    m = len(pts)
    X = np.array(pts,dtype=np.int32).T
    inv = np.eye(m,dtype=np.int32)
    chosen = []
    degrees = []
    for d,expected in enumerate(profile):
        for e in combinations_with_replacement(range(n),d):
            if any(e.count(i)>2 for i in e):
                continue
            v = np.ones(m,dtype=np.int32)
            for i in e:
                v = v*X[i]%3
            r = len(chosen)
            residual = inv[r:] @ v % 3
            nz = np.flatnonzero(residual)
            if not len(nz):
                continue
            j = r+nz[0]
            row = inv[j]*residual[nz[0]]%3
            vals = inv @ v % 3
            active = np.flatnonzero(vals)
            inv[active] = (inv[active]-vals[active,None]*row)%3
            inv[j] = inv[r]
            inv[r] = row
            chosen.append(v)
            degrees.append(d)
            if len(chosen)==m:
                break
        assert len(chosen)==expected
        if len(chosen)==m:
            assert all(t==m for t in profile[d:])
            break
    M = np.column_stack(chosen)
    assert np.array_equal(inv @ M % 3,np.eye(m))
    coords = inv @ targets % 3
    assert np.array_equal(M @ coords % 3,targets)
    costs = [degrees[np.flatnonzero(c)[-1]] for c in coords.T]
    return costs,rref(coords[profile[3]:])


def compare(predicted,path):
    raw = defaultdict(list)
    for line in path.read_text().splitlines():
        w,x,s,p,h = line.split()
        raw[int(x),int(s)].append((tuple(map(int,p)),int(h)))
    assert sum(map(len,raw.values()))==5504
    for (x,s,k),(profile,pts) in sorted(predicted.items()):
        fibers = defaultdict(set)
        for p,h in raw[x,s]:
            fibers[p[:2*k]].add(h)
        assert sorted(pts)==sorted(fibers)
        parts = blocks(fibers)
        for labels in fibers.values():
            assert sum(labels<=b for b in map(set,parts))==1
        T = np.array([[int(next(iter(fibers[p])) in b) for b in parts]
                      for p in pts],dtype=np.int32)
        costs,checks = solve(pts,profile,T)
        print(x,s,k,'points',len(pts),'mixed',sum(len(v)>1 for v in fibers.values()),
              'ranks',*profile)
        print('  blocks and degrees',*('+'.join(map(str,b))+'='+str(d)
                                      for b,d in zip(parts,costs)))
        print('  quotient',len(checks),'checks',*(''.join(map(str,r)) for r in checks))


if __name__=='__main__':
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('ghost')/'rows.txt'
    compare(dict(predict()),path)
