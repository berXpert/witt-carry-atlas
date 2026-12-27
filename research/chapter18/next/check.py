"""Compare the 44D obstruction and its reduction on two-unit ties."""
from collections import Counter
from pathlib import Path
from runpy import run_path
import sys
from fractions import Fraction
base = Path(__file__).resolve().parents[1]
api = run_path(str(base/"prefix/ties.py"))
load, first, pw = (api[name] for name in ("load", "first", "power"))


def power(p, n):
    return pw(p, n, 3)


def candidates():
    graph = [tuple(map(int, line.split())) for line in
             (base.parents[1]/"ternary/pairs/pairs243.txt").read_text().splitlines()]
    paths = {0: ""}
    todo = [0]
    for i in todo:
        for digit, target in enumerate(graph[i][2:]):
            if target not in paths:
                paths[target] = paths[i]+str(digit)
                todo.append(target)
    return {w: graph[i][0]//2 for i,w in paths.items()
            if w and w[-1] != '0' and graph[i][0] % 6 == 0
            and 2*graph[i][0] <= graph[i][1] <= 243}


def scan(binary):
    counts = Counter()
    jobs = {}
    tails = {}
    for r, (a,b) in load(binary, {w:5*D for w,D in roots.items()}):
        D = roots[r]
        assert first(a)[0] == 2*D
        for sign in (1,-1):
            X = [sign*x % 3 for x in a[2*D:]]
            for c in (1,-1):
                N = [(sign*y-(c+1)*p) % 3 for y,p in zip(b[4*D:], power(X, 2))]
                if any(N[:2*D//3]):
                    continue
                n = N[2*D//3:] + [0]*(2*D//3)
                X = X[:2*D+1]
                n = (n+[0]*(2*D+1))[:len(X)]
                for digit in (1,-1):
                    L = c-digit
                    t = r + str(c*sign % 3) + str(digit*sign % 3)
                    A = power(n,9)
                    B = power(X,21)
                    H = (A[-1]+(1+L)*B[-1]+(1+digit)*n[0]*X[0]-L)%3
                    P = [(x+(1+L)*y)%3 for x,y in zip(A,B)]
                    P[-1] = H
                    if P[0]:
                        continue
                    counts["eligible"] += 1
                    jobs[t] = D,sign,P
    print("R",len(roots),"eligible ties",len(jobs))
    for t,(a,b) in load(binary,{w:15*D for w,(D,_,_) in jobs.items()}):
        D,sign,P = jobs[t]
        assert first(a)[0] == 6*D and first(b)==(12*D,sign)
        g = [sign*x % 3 for x in a[6*D:8*D+1]]
        E = [(sign*y-x) % 3 for x,y in zip(power(a[6*D:],2),b[12*D:])]
        assert first(E)[0] == 2*D
        e = E[2*D:]+[0]*D
        obs = [(x+y)%3 for x,y in zip(power(g,7),power(e,3))]
        obs[-1] = (obs[-1]+g[0]*e[0])%3
        assert P == obs, t
        j = first(P)[0] if any(P) else 2*D+1
        counts["higher" if j>2*D else "equal" if j==2*D else "intermediate"] += 1
        if j>2*D:
            print("candidate",t,D,sign)
            v = t + ("0211022" if sign==1 else "0122011")
            for c in [1,-1]:
                tails[v+"00"+str(c % 3)*2] = D,c
    print(sorted(counts.items()))
    print("word D d alpha e beta J I lc J/d")
    for w,(a,b) in load(binary,{w:1330*D for w,(D,_) in tails.items()}):
        D,c = tails[w]
        d,A = first(a)
        e,B = first(b)
        assert (d,e,B) == (1134*D,1296*D,-c)
        p = power(a[d:d+34*D+1],8)
        q = power(b[e:e+34*D+1],7)
        j,C = first([(x-B*y)%3 for x,y in zip(q,p)])
        assert j > 26*D
        assert first([(x+B*y)%3 for x,y in zip(q,p)]) == (0,c)
        print(w,D,d,A,e,B,j,8*d+j,C,Fraction(j,d),flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    roots = candidates()
    scan(sys.argv[1])
