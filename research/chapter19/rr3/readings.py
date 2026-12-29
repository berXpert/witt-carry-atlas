"""Direct ghost evaluation, including interpolants and dual lower certificates."""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement
import numpy as np


def solve(points, targets, profile):
    n = len(points[0])
    m = len(points)
    x = np.array(points,dtype=np.int32).T
    inverse = np.eye(m,dtype=np.int32)
    pivots, allcols = [], []
    for d,expected in enumerate(profile):
        for e in combinations_with_replacement(range(n),d):
            if any(e.count(i)>2 for i in e):
                continue
            col = np.ones(m,dtype=np.int32)
            for i in e:
                col = col*x[i]%3
            allcols.append((d,col))
            if len(pivots)==m:
                continue
            vals = inverse @ col % 3
            r = len(pivots)
            nz = np.flatnonzero(vals[r:])
            if len(nz):
                j = r+nz[0]
                row = inverse[j]*vals[j]%3
                inverse = (inverse-vals[:,None]*row)%3
                inverse[j] = inverse[r]
                inverse[r] = row
                pivots.append((e,col))
        assert len(pivots)==expected
        if len(pivots)==m:
            assert all(rank==m for rank in profile[d:])
            break
    M = np.column_stack([col for _,col in pivots])
    assert np.array_equal(inverse @ M % 3,np.eye(m))
    answers = {}
    for h,target in targets.items():
        coefs = inverse @ target % 3
        assert np.array_equal(M @ coefs % 3,target)
        if not coefs.any():
            answers[h] = 'zero'
            continue
        j = np.flatnonzero(coefs)[-1]
        degree = len(pivots[j][0])
        w = inverse[j]*coefs[j]%3
        assert w @ target % 3 == 1
        assert all(w @ col % 3 == 0 for d,col in allcols if d<degree)
        formula = ''.join(('+' if c==1 else '-')+(''.join('abcdefghij'[i] for i in e) or '1')
                          for c,(e,_) in zip(coefs,pivots) if c)
        answers[h] = f'degree={degree} P={formula} w='+''.join(map(str,w))
    # Modulo cubics, how many independent directions do the depth
    # indicators contribute? Only ask once every indicator descends.
    depths = (3402,3564,3618,3636,3642)
    if all(h in targets for h in depths):
        coords = inverse @ np.column_stack([targets[h] for h in depths]) % 3
        assert not coords[profile[3]:,0].any()
        assert not (coords[profile[3]:,1:].sum(axis=1)%3).any()
        rank = 0
        # The nullspace contains constants and the first indicator.
        # The three remaining independent columns suffice for rank 3.
        a = coords[profile[3]:,1:4].copy()
        for col in range(3):
            nz = np.flatnonzero(a[rank:,col])
            if len(nz):
                i = rank+nz[0]
                v = a[i]*a[i,col]%3
                a[i] = a[rank]
                a[rank] = v
                tail = a[rank+1:]
                tail[:] = (tail-tail[:,col,None]*v)%3
                rank += 1
        if rank==0:
            assert not coords[profile[3]:].any()
        answers['quotient'] = str(rank)
    return answers


def three_planes(x,k,fibers):
    # Affine bases on the full equal-sign image, truncated after k pairs.
    for h,words in [
        (3618,('0201000000','0212000000','1001000000')),
        (3636,('0000200000','0011010000','1100120000')),
        (3642,('0202000000','0210012000','1000200000'))]:
        a,b,c = [np.array(list(map(int,w[:2*k]))) for w in words]
        flat = {tuple(x*((1-i-j)*a+i*b+j*c)%3) for i in range(3) for j in range(3)}
        assert len(flat)==9
        assert sorted(fibers[p][0][1] for p in flat)==[3402]*6+[3564]*2+[h]


def compare(result,path):
    groups = defaultdict(list)
    for line in path.read_text().splitlines():
        word,x,s,slots,h = line.split()
        groups[int(x),int(s)].append((word,tuple(map(int,slots)),int(h)))
    assert sum(map(len,groups.values()))==1344
    for (x,s,k),(ranks,pts) in sorted(result.items()):
        fibers = defaultdict(list)
        for word,p,h in groups[x,s]:
            fibers[p[:2*k]].append((word,h,p))
        points = sorted(fibers)
        assert points==sorted(pts)
        if k>=3 and x==s:
            three_planes(x,k,fibers)
        print(x,s,k,'ranks',*ranks)
        targets,answers = {},{}
        for h in sorted({h for _,_,h in groups[x,s]}):
            conflict = min(((w,v) for f in fibers.values()
                            for (w,i,_),(v,j,_) in combinations(sorted(f),2)
                            if (i==h)!=(j==h)),default=None)
            if conflict:
                answers[h] = 'conflict '+' '.join(conflict)
            else:
                targets[h] = [int(fibers[p][0][1]==h) for p in points]
        if k<5 and len(pts)==len(result[x,s,k+1][1]):
            for i in (2*k,2*k+1):
                targets['abcdefghij'[i]] = [fibers[p][0][2][i] for p in points]
        answers.update(solve(points,targets,ranks))
        for name in sorted(answers,key=str):
            print(name,answers[name])
