"""Coordinate minimax over F3, with an independent completion game."""
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

def reduce_rows(rows):
    basis = {}
    for r in rows:
        x = list(r)
        for i, v in sorted(basis.items()):
            if x[i]:
                x = [(a-x[i]*b)%3 for a,b in zip(x,v)]
        if not any(x):
            continue
        p = next(j for j,a in enumerate(x) if a)
        x = [a*x[p]%3 for a in x]
        for j, v in list(basis.items()):
            if v[p]:
                basis[j] = [(a-v[p]*b)%3 for a,b in zip(v,x)]
        basis[p] = x
    return tuple(tuple(v) for _,v in sorted(basis.items()))

def kernel(rows, width):
    R = reduce_rows(rows)
    pivots = [r.index(1) for r in R]
    for i in range(width):
        if i not in pivots:
            u = [0]*width
            u[i] = 1
            for p, r in zip(pivots, R):
                u[p] = -r[i]%3
            yield tuple(u)

def project(H,i):
    return reduce_rows(r[:i]+r[i+1:] for r in H)

def fixed(H):
    """Delete all nonzero coordinate forms except the largest parallel class."""
    counts = Counter()
    for f in zip(*H):
        if any(f):
            c = next(x for x in f if x)
            counts[tuple(x*c%3 for x in f)] += 1
    return sum(counts.values())-max(counts.values(), default=0)

def hyperplanes(K):
    """Normalize the first nonzero coefficient of the defining functional."""
    for p in range(len(K)):
        for tail in product(range(3),repeat=len(K)-1-p):
            yield reduce_rows(K[:p]+tuple(
                tuple((a-c*b)%3 for a,b in zip(r,K[p]))
                for c,r in zip(tail,K[p+1:])))

@lru_cache(None)
def value(H):
    """Minimax query cost from independent observed columns in even dimension."""
    if not H:
        return 0
    options = []
    for i in range(len(H[0])):
        K = project(H,i)
        if len(K)==len(H):
            options.append(value(K))
        else:
            options.append(max(map(value,hyperplanes(K))))
    return 1+min(options)

def costs(columns,m,I):
    observed = tuple(columns[i] for i in I)
    if len(reduce_rows(observed))<len(I):
        return (0,0)
    H = reduce_rows(tuple(v[i] for i in range(m) if i not in I)
                    for v in kernel(observed,m))
    return fixed(H),value(H)

def mixed():
    for n in (10,11):
        for line in Path(f'research/chapter14/rank{n}/replay.txt').read_text().splitlines():
            if line.startswith(('retained, corrected','rectangular')):
                A = [tuple(map(int,r.split(', '))) for r in line.rsplit('[',1)[1][:-1].split('; ')]
                cols = tuple(zip(*A))
                m = len(A)
                k = max(1,m-5)
                groups = Counter(costs(cols,m,I) for I in combinations(range(m-1),k))
                print(m,k,costs(cols,m,range(k)),sorted(groups.items()))
mixed()
def pfaffian(M,I):
    if len(I)==2:
        return M[I[0]][I[1]]
    return sum((-1)**(j+1)*M[I[0]][I[j]]*pfaffian(M,I[1:j]+I[j+1:])
               for j in range(1,len(I)))

def game(m,known):
    # Exhaustive rank outcomes and literal column answers, no interval formula.
    k = len(known)
    todo = tuple(range(k,m))
    pairs = list(combinations(todo,2))
    labels = []
    answers = []
    for entries in product(range(3),repeat=len(pairs)):
        cols = [[0]*m for _ in range(m)]
        for j, v in enumerate(known):
            for i, a in enumerate(v):
                cols[j][i],cols[i][j] = a,-a%3
        for (i,j),a in zip(pairs,entries):
            cols[i][j],cols[j][i] = a,-a%3
        labels.append(pfaffian(cols,tuple(range(m)))%3!=0)
        answers.append(tuple(bytes(v) for v in cols))

    # For each revealed subset, record which observations still admit both labels.
    amb = {}
    fixed_cost = m
    for size in range(len(todo)+1):
        for I in combinations(todo,size):
            table = {}
            for i,row in enumerate(answers):
                key = tuple(row[j] for j in I)
                table[key] = table.get(key,0) | (1<<labels[i])
            amb[I] = {x for x,v in table.items() if v==3}
            if not amb[I]:
                fixed_cost = min(fixed_cost,size)

    # At a mixed node minimize over next columns, maximize over possible replies.
    V = {}
    for I in reversed(amb):
        if not amb[I]:
            V[I] = {}
            continue
        child_costs = []
        for j in todo:
            if j in I:
                continue
            J = tuple(sorted(I+(j,)))
            p = J.index(j)
            worst = defaultdict(int)
            for key,c in V[J].items():
                prefix = key[:p]+key[p+1:]
                worst[prefix] = max(worst[prefix],c)
            child_costs.append(worst)
        V[I] = {x:1+min(D[x] for D in child_costs) for x in amb[I]}
    result = (fixed_cost,V[()].get((),0))
    assert result==costs(known,m,range(k)),(result,known)
    return result

for k in range(4):
    counter = Counter()
    pairs = [(i,j) for i in range(k) for j in range(i+1,4)]
    for xs in product(range(3),repeat=len(pairs)):
        cols = [[0]*4 for _ in range(k)]
        for (i,j),x in zip(pairs,xs):
            cols[i][j] = x
            if j<k:
                cols[j][i] = -x%3
        counter[game(4,cols)] += 1
    print("4x4",k,sorted(counter.items()))
for w in range(6):
    print("6x6 support",w,game(6,[(0,)*(6-w)+(1,)*w]))
