"""C14.190. Independent counts, separating continuations and row tests."""
from itertools import combinations, product
from math import comb
from random import Random

if not __debug__:
    raise RuntimeError("enable assertions")


def rank(A):
    rows = [list(v) for v in A]
    k = 0
    for j in range(len(rows)):
        pivot = next((i for i in range(k, len(rows)) if rows[i][j]), None)
        if pivot is None:
            continue
        rows[pivot], rows[k] = rows[k], rows[pivot]
        for i in range(k+1, len(rows)):
            c = rows[i][j] * rows[k][j]
            rows[i] = [(x-c*y) % 3 for x,y in zip(rows[i], rows[k])]
        k += 1
    return k


def matrix(n, entries):
    M = [[0]*n for _ in range(n)]
    for (i,j), a in zip(combinations(range(n), 2), entries):
        M[i][j], M[j][i] = a, -a % 3
    return M


def plane_sum(n):
    return matrix(n, (int(i%2 == 0 and j == i+1) for i,j in combinations(range(n),2)))


def dot(x,y):
    return sum(a*b for a,b in zip(x,y)) % 3


def append(A, row):
    assert len(A) == len(row)
    return [a+[-b % 3] for a,b in zip(A,row)] + [list(row)+[0]]


def last_read(M):
    A = [r[:-1] for r in M[:-1]]
    v = [w for w in product(range(3), repeat=len(A)) if any(w) and
         all(dot(w,r)==0 for r in A)]
    assert len(v) == 3**(len(A)-rank(A))-1
    return len(v) == 2 and dot(M[-1][:-1],v[0]) != 0


def scaling():
    # Both row and column scaling are independently allowed in the last test.
    wins = 0
    for t in product(range(3), repeat=6):
        M = matrix(4,t)
        good = rank(M)==4
        assert last_read(M)==good
        wins += good
        # Exhaust column rescalings. Left multiplication preserves the kernel.
        for ds in product((1,2), repeat=3):
            B = [[(1+i%2)*x*d % 3 for x,d in zip(row,ds+(1,))]
                 for i,row in enumerate(M)]
            assert last_read(B)==good
    assert wins == 468
    # Identical zero verdicts on every current-row linear test.
    M = matrix(4,[1,1,0,0,1,1])
    N = matrix(4,[2,1,0,0,1,1])
    assert rank(M)==2 and rank(N)==4
    for i in range(4):
        for w in product(range(3), repeat=i):
            assert bool(dot(w,M[i][:i])) == bool(dot(w,N[i][:i]))
    print("quartets, column rescalings each, wins",729,8,wins)


def separates(i, row, other):
    # Same earlier prefix. Complete by one or two vertices with common entries.
    first = plane_sum(i-1)
    M,N = append(first,row),append(first,other)
    for j in range(i):
        u = [int(t==j) for t in range(i)]
        X,Y = append(M,u),append(N,u)
        if i%2:
            if (rank(X)==i+1) != (rank(Y)==i+1):
                return True
            continue
        for k in range(j+1,i):
            for c in range(3):
                v = [int(t==k) for t in range(i)] + [c]
                if (rank(append(X,v))==i+2) != (rank(append(Y,v))==i+2):
                    return True
    return False


def lower_checks():
    # Odd canonical radicals have last coordinate 1 and a nonzero earlier
    # coordinate after the row changes. A unit vector suffices for this pair.
    count = 0
    for i in range(2,6):
        row = plane_sum(i)[-1][:-1]
        for other in product(range(3),repeat=i-1):
            if tuple(row) != other:
                assert separates(i,row,other)
                count += 1
    print("separated prefixes through size five",count)


def counts():
    # Independent rank-path enumeration by arrival of one row at a time.
    law = {0:1}
    for i in range(1,9):
        new = {}
        for d, mass in law.items():
            up = 3**(i-1-d)
            new[d+1] = new.get(d+1,0) + mass*up
            if d:
                new[d-1] = new.get(d-1,0) + mass*(3**(i-1)-up)
        law = new
        assert sum(law.values())==3**comb(i,2)
        if i%2==0:
            m = i//2
            GL = 1
            Sp = 1
            for j in range(i):
                GL *= 3**i-3**j
            for j in range(1,m+1):
                Sp *= (3**(2*j)-1)*3**(2*j-1)
            assert GL == law[0]*Sp
            assert law[0] % 3**(m*(m-1)) == 0
            assert law[0] % 3**(m*(m-1)+1) != 0
            print("size, invertible, unrestricted, one pass",i,law[0],
                  m*m,comb(i-1,2)+1)


counts()
scaling()
lower_checks()
rng = Random(190)
for n in (6,8):
    for _ in range(64):
        M = matrix(n, (rng.randrange(3) for _ in range(comb(n,2))))
        assert last_read(M)==(rank(M)==n)
    print("sampled final decisions",n,64)
