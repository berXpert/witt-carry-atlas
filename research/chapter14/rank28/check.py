"""C14.186: deterministic finite linear-algebra and counting checks."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
from random import Random

if not __debug__:
    raise RuntimeError("enable assertions")


def matrix(n, vals):
    M = [[0]*n for _ in range(n)]
    for (i,j),v in zip(combinations(range(n),2),vals):
        M[i][j], M[j][i] = v, (-v)%3
    return M


def rank(M):
    M = [row[:] for row in M]
    r = 0
    for j in range(len(M)):
        i = next((i for i in range(r,len(M)) if M[i][j]), None)
        if i is None:
            continue
        M[r],M[i] = M[i],M[r]
        for k in range(r+1,len(M)):
            factor = M[k][j]*M[r][j]
            M[k] = [(x-factor*y)%3 for x,y in zip(M[k],M[r])]
        r += 1
    return r


def adaptive(n, values):
    # Every matrix entry here is a coefficient vector, not a trit.
    N = comb(n,2)
    zero = (0,)*N
    C = [[zero]*n for _ in range(n)]
    for u,(i,j) in enumerate(combinations(range(n),2)):
        C[i][j] = tuple(int(v==u) for v in range(N))
        C[j][i] = tuple((-x)%3 for x in C[i][j])
    cost = 0
    while C:
        n = len(C)
        row = [0]+[sum(x*y for x,y in zip(t,values))%3 for t in C[0][1:]]
        cost += n-1
        if not any(row):
            return False,cost
        p = next(i for i,x in enumerate(row) if x)
        keep = [i for i in range(1,n) if i!=p]

        def project(i,j):
            # Replace e_i by e_i - row[i]/row[p] e_p, similarly for j.
            return tuple((x-row[p]*(row[i]*y+row[j]*z))%3
                         for x,y,z in zip(C[i][j],C[p][j],C[i][p]))
        C = [[project(i,j) for j in keep] for i in keep]
    return True,cost


def quartet():
    hits = fixed = skipped = 0
    for t in product(range(3),repeat=6):
        a,b,c,d,e,f = t
        M = matrix(4,t)
        good = rank(M)==4
        assert good == ((d*c-b*e+a*f)%3!=0)
        assert adaptive(4,t)==(good,4 if a or b or c else 3)
        skipped += not (a or b or d)
        if a and f and not b and not d:
            assert good
            fixed += 1
        hits += good
    assert (fixed,hits,skipped)==(36,468,27)
    print("quartet: fixed, adaptive, leading triple zero",fixed,hits,skipped)


def counts():
    # Nullity path and pivot recurrence are computed independently.
    rng = Random(186)
    mass = {0:Q(1)}
    count = 1
    for n in range(1,9):
        nxt = defaultdict(Q)
        for d,w in mass.items():
            nxt[d+1] += w/3**d
            if d:
                nxt[d-1] += w*(1-Q(1,3**d))
        mass = nxt
        assert sum(mass.values())==1
        if n%2:
            continue
        m,N = n//2,comb(n,2)
        count *= (3**(n-1)-1)*3**(n-2)
        assert Q(count,3**N)==mass[0]
        assert count%3**(N-m*m)==0 and count%3**(N-m*m+1)!=0
        print("order, total entries, adaptive cost, success mass",n,N,m*m,mass[0])
        if n>4:
            for _ in range(512):
                t = [rng.randrange(3) for _ in range(N)]
                ok,cost = adaptive(n,t)
                assert ok==(rank(matrix(n,t))==n)
                assert cost<=m*m and (not ok or cost==m*m)


def four_tails():
    # Every nonzero residue of an exponent or section coefficient is allowed.
    checked = 0
    for a in range(1,4):
        for w in product(range(3),repeat=4):
            A = [i for i in range(a) if w[i]]
            B = [j for j in range(a,4) if w[j]]
            if not A or not B:
                continue
            cut = [A[0],B[0]]
            keep = [i for i in range(4) if i not in cut]
            P = [[int(i==j) for j in keep] for i in range(4)]
            for i in cut:
                P[i] = [(-w[j]*w[i])%3 if (j<a)==(i<a) else 0 for j in keep]
            for s in range(3):
                T = [[s*(x*v-y*u)%3 for u,v in P] for x,y in P]
                assert rank(T)==2*bool(s)
                for side in (A,B):
                    assert all(sum(w[i]*row[i] for i in side)%3==0 for row in T)
                for i,j in product(A,B):
                    k,l = (u for u in range(4) if u not in (i,j))
                    assert bool(T[k][l])==bool(s)
                if s and len(A)+len(B)==4:
                    for i,j in combinations(range(4),2):
                        assert bool(T[i][j])==((i<a)!=(j<a) if a==2 else i in (A if a==3 else B) and j in (A if a==3 else B))
                checked += 1
    assert checked==504
    print("four-tail pullbacks",checked)


quartet()
counts()
four_tails()
