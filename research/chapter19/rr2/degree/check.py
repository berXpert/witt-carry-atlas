"""RR2. Degree certificates on nine-unit histories, using sparse slots."""
from collections import defaultdict
from itertools import combinations, product
from math import prod
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("enable assertions")

support = run_path(str(Path(__file__).resolve().parents[3] / 'chapter18/support/check.py'))
depths = (1134, 1188, 1206, 1212)
names = "uvrtabcd"


def dot(a,b):
    return sum(x*y for x,y in zip(a,b)) % 3


def trits(p):
    return ''.join(map(str,p))


def monomials(n,d):
    for e in product(range(3),repeat=n):
        if sum(e)==d:
            yield ''.join(x*k for x,k in zip(names,e)) or '1', e


def solve(points, targets):
    # Eliminate one column at a time on the augmented array [evaluation | identity].
    # Residual rows give lower certificates, pivot rows give interpolants.
    m = len(points)
    n = len(points[0])
    basis = [[int(i==j) for i in range(m)] for j in range(m)]
    rank = 0
    ranks, terms, cols = [], [], []
    answers, witnesses = {}, {}
    for d in range(2*n+1):
        for label,g in targets.items():
            if label not in answers:
                w = next(row for row in basis[rank:] if dot(row,g))
                witnesses[label] = [v*dot(w,g)%3 for v in w]
        for name,e in monomials(n,d):
            col = [prod(x**a for x,a in zip(p,e))%3 for p in points]
            vals = [dot(row,col) for row in basis]
            pivot = next((i for i in range(rank,m) if vals[i]),None)
            if pivot is not None:
                row = [v*vals[pivot]%3 for v in basis[pivot]]
                for i,c in enumerate(vals):
                    if c:
                        basis[i] = [(u-c*v)%3 for u,v in zip(basis[i],row)]
                basis[pivot],basis[rank] = basis[rank],row
                terms.append((name,col))
                rank += 1
            cols.append((d,col))
        ranks.append(rank)
        for label,g in targets.items():
            if label in answers or any(dot(row,g) for row in basis[rank:]):
                continue
            w = witnesses[label]
            assert dot(w,g)==1 and all(not dot(w,col) for degree,col in cols if degree<d)
            coefs = [dot(row,g) for row in basis[:rank]]
            assert all(dot(coefs,v)==y for v,y in zip(zip(*(c for name,c in terms)),g))
            formula = ''.join(('+' if c==1 else '-')+name
                              for c,(name,_) in zip(coefs,terms) if c)
            answers[label] = f'deg={d} P={formula} w={trits(w)}'
        if rank==m:
            break
    assert rank==m and len(targets)==len(answers)
    return ranks, answers


def report(x,s,words,k):
    n = 2*k
    fibers = defaultdict(list)
    for w,(p,h) in words.items():
        fibers[p[:n]].append((w,h))
    points = sorted(fibers)
    targets,labels = {},{}
    for d in depths:
        conflict = min(((a,b,p,ha,hb) for p,f in fibers.items()
                        for (a,ha),(b,hb) in combinations(sorted(f),2)
                        if (ha==d)!=(hb==d)),default=None)
        if conflict:
            a,b,p,ha,hb = conflict
            labels[d] = f'conflict {trits(p)} {a}/{ha} {b}/{hb}'
        else:
            targets[d] = [int(fibers[p][0][1]==d) for p in points]
    if n<8 and len({p[:n+2] for p,h in words.values()})==len(points):
        for j in (n,n+1):
            slot = [words[fibers[p][0][0]][0][j] for p in points]
            if any(slot):
                targets[names[j]] = slot
            else:
                labels[names[j]] = 'zero'
    ranks,answers = solve(points,targets)
    labels.update(answers)
    print(f'x={x} s={s} k={k} histories={len(words)} points={len(points)} ranks={ranks}')
    print('Y',' '.join(map(trits,points)))
    for label in (*depths,*names[n:n+2]):
        if label in labels:
            print(label,labels[label])


sectors = defaultdict(dict)
for w,A,B in support['histories'](4):
    x,s = A[0],B[0]
    if not s:
        continue
    i = support['first'](A,B)
    assert i in range(4)
    p = tuple(v for pair in zip(A[1:],B[1:]) for v in pair)
    sectors[x,s][w] = (p,1215-3**(4-i))

for x,s in product((1,2),repeat=2):
    words = sectors[x,s]
    assert len(words)==(80 if x==s else 96)
    for k in range(1,5):
        report(x,s,words,k)


# The short geometric lower bounds do not depend on the pivot choices.
def image(sign,k):
    out = defaultdict(set)
    for p,h in sectors[1,sign].values():
        out[p[:2*k]].add(h)
    return out


equal = image(1,2)
for i in range(3):
    assert equal[0,2,i,2] == [{1188},{1188},{1206}][i]
    assert equal[2,2,i,2] == {1134}
    assert equal[0,2,0,i] == [{1188},{1206},{1188}][i]
    assert equal[1,1,1,i] == [{1188},{1188},{1212}][i]

opposite = image(2,4)
for i,j in product(range(3),repeat=2):
    assert opposite[i,2-i,j,2-j,0,0,0,0] == ({1134} if i else {1188} if j else {1206})

for (u,v,r,t,a,b,c,d),h in sectors[1,1].values():
    assert c*(1+c+t)%3 == (h==1212)
