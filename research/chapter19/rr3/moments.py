"""RR3. Degree-specific moment propagation without a word census."""
from collections import defaultdict
from itertools import product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("enable assertions")


# A vector over F3 is a pair of disjoint bit sets for entries +1 and -1.
def times(v,w):
    a,b = v
    c,d = w
    return (a&c)|(b&d), (a&d)|(b&c)


def plus(v,w):
    a,b = v
    c,d = w
    return ((a&~(c|d))|(c&~(a|b))|(b&d),
            (b&~(c|d))|(d&~(a|b))|(a&c))


def insert(piv,v):
    while v[0]|v[1]:
        bits = v[0]|v[1]
        bit = bits & -bits
        if v[1]&bit:
            v = v[::-1]
        if bit not in piv:
            piv[bit] = v
            return True
        v = plus(v,piv[bit][::-1])
    return False


def independent(points,d):
    """Pivot point indices from the column span up to total degree d."""
    cols = []
    for col in zip(*points):
        cols.append(tuple(sum(1<<i for i,v in enumerate(col) if v==t) for t in (1,2)))
    piv = {1:((1<<len(points))-1,0)}
    frontier = list(piv.values())
    for _ in range(d):
        new = []
        for v in frontier:
            for c in cols:
                w = times(v,c)
                if insert(piv,w):
                    new.append(w)
        frontier = new
        if not new or len(piv)==len(points):
            break
    return [points[i.bit_length()-1] for i in sorted(piv)]


def advance(p,x,z,a,b,k):
    y = [(v+a*x*u)%3 for u,v in zip(p[::2],p[1::2])]
    out = [p[0]+a-b*z*z, y[0]]
    for j in range(1,k):
        out.extend((p[2*j]+a*x*p[2*j-2]+b*z*y[j-1],y[j]))
    return tuple(v%3 for v in out)


def propagate(x,k,d):
    states = {(-x)%3:[(0,)*(2*k)]}
    for j in range(5):
        candidates = defaultdict(set)
        for beta,rows in states.items():
            for a,b in product((1,2),repeat=2):
                z = (beta-a)%3
                if j==4 and not z:
                    continue
                candidates[z].update(advance(p,x,z,a,b,k) for p in rows)
        states = {z:independent(sorted(ps),d) for z,ps in candidates.items()}
    return states


def predict():
    for x,k in product((1,2),range(1,6)):
        done = set()
        ranks = {1:[],2:[]}
        for d in range(4*k+2):
            for s,rows in propagate(x,k,d).items():
                if s in done:
                    continue
                r = ranks[s]
                r.append(len(rows))
                if d and r[-1]==r[-2]:
                    done.add(s)
                    yield (x,s,k),(r,rows)
            if len(done)==2:
                break
        assert len(done)==2


if __name__=='__main__':
    result = dict(predict())
    if len(sys.argv)>1 and sys.argv[1]=='--predict':
        for key,(r,pts) in sorted(result.items()):
            print(*key,*r)
    else:
        from readings import compare
        path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('ghost')/'rows.txt'
        compare(result,path)
