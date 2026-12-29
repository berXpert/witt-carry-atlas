"""RR26. Forced opposite-sign half, extra points and equality projections."""
from itertools import combinations, product as tuples
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('python3 -B check.py path/to/51.txt (enable assertions)')

root = Path(__file__).resolve().parents[2]
ops = run_path(str(root/'rr21/review/check.py'))
pack, times, insert = (ops[k] for k in ('pack','product','insert'))
points = sorted({tuple(map(int,s)) for s in Path(sys.argv[1]).read_text().splitlines()})
assert len(points)==720 and all(len(p)==46 for p in points)
O = [p for p in points if p[28] and p[0]!=p[23]]
T = [p for p in points if not p[2]]
assert len(O)==len(T)==324 and set(O).isdisjoint(T)


def params(p):
    return p[0],p[11],p[14],p[17],p[20]


def check_boxes():
    box = set(tuples((1,2),(1,2),*([range(3)]*4)))
    assert {(p[0],p[28],*params(p)[1:]) for p in O}==box
    assert {(p[0],(p[34]-p[5])%3,p[34],p[37],p[40],p[43]) for p in T}==box


def equations(p):
    u,v = p[:23],p[23:]
    x = u[0]
    q = [x,-x,x,0,0,u[5],x]+[-t for t in v[7:]]
    q[8] += x
    q[11] -= v[7]
    q[14] -= v[8]+x
    q[17] -= v[9]
    q[20] -= v[10]
    q.extend([x,0,x,0,0,0,-x,*v[7:]])
    return [(i-j)%3 for i,j in zip(p,q)]+[((u[5]-v[7])**2-1)%3]


def span(vectors):
    out = {}
    for v in vectors:
        insert(out,v)
    return out


def ranks(rows):
    one = (1<<len(rows))-1,0
    linear = span(map(pack,zip(*rows)))
    *eq,quad = map(pack,zip(*map(equations,rows)))
    C,K = span([one]),{}
    front = [one],[]
    for d in range(11):
        yield C,K
        if d==10:
            return
        for B,F in zip((C,K),front):
            new = [v for p in F for q in linear.values() if (v:=insert(B,times(p,q)))]
            for p in eq if B is K and d==0 else [quad] if B is K and d==1 else []:
                if (v:=insert(B,p)):
                    new.append(v)
            F[:] = new


def orthogonal(v,S):
    for t in S.values():
        a,b = times(v,t)
        if (bin(a).count('1')-bin(b).count('1'))%3:
            return False
    return True


def top():
    C,K = next((C,K) for d,(C,K) in enumerate(ranks(points)) if d==9)
    assert (len(C),len(K))==(718,717)
    A = pack(p[0]*p[28]%3 if p in O else 0 for p in points)
    B = pack(p[0]*(p[34]-p[5])%3 if p in T else 0 for p in points)
    H = pack(int(p in O) for p in points)
    assert orthogonal(A,C) and orthogonal(B,C)
    assert orthogonal(H,K) and not orthogonal(H,C)
    assert len(span([A,B,H]))==3
    print('degree 9 dimensions',len(C),len(K),'dual bases verified')


# After cancelling the common nonzero factor x on the extra half.
missing = {2:('v','h'), 3:('v','h','vv'), 4:('vv',)}
def monomials(d,variables):
    for exps in tuples(*[range(2 if s=='x' else 3) for s in variables]):
        if sum(exps)<=d-1 and (d!=2 or sum(exps)):
            yield ''.join(s*j for s,j in zip(variables,exps))


def model(rows,variables):
    cols = {s:pack(r[i] for r in rows) for i,s in enumerate(variables)}
    for d in (2,3,4):
        C,K = [],[]
        for m in monomials(d,variables):
            a = (1<<len(rows))-1,0
            for s in m:
                a = times(a,cols[s])
            C.append(a)
            if m not in missing[d]:
                K.append(a)
        yield C,K,len(missing[d])


def check_half(sign):
    P = [p for p in O if p[0]*p[28]%3==sign]
    base = [p for p in points if p not in P]
    assert len(P)==162
    x = pack(p[0] for p in P)
    models = list(model(list(map(params,P)),'xuvch'))
    dims = []
    for d,(C,K) in enumerate(ranks(base+P)):
        if d==1:
            assert len(C)-len(K)==8
            assert sum(j<162 for j in C)==sum(j<162 for j in K)
        if 2<=d<=4:
            pair = []
            for B,expected in zip((C,K),models[d-2][:2]):
                supported = [times(x,p) for j,p in B.items() if j<len(P)]
                assert len(supported)==len(expected)==len(span(supported+expected))
                pair.append(len(supported))
            dims.append(tuple(pair))
        if d==4:
            break
    half = [len(c)-len(k) for c,k in ranks(P)]
    assert half==[1,5,14,26,35,35,26,14,5,1,0]
    print('xw',sign,'supported dimensions',dims,'half defect',half)


def preserves(models,mask):
    def rank(vectors):
        return len(span((a&mask,b&mask) for a,b in vectors))
    return all(rank(C)-rank(K)==n for C,K,n in reversed(models))


def layouts():
    keys = list(tuples((1,2),range(3),range(3)))
    models = list(model(keys,'xvh'))
    def mask(subset):
        return sum(1<<(17-keys.index(p)) for p in subset)
    assert not any(preserves(models,mask(s)) for s in combinations(keys,7))
    good = {frozenset(s) for s in combinations(keys,8) if preserves(models,mask(s))}
    expected = set()
    for A,B,C in tuples(range(3),repeat=3):
        if A!=C:
            expected.add(frozenset([(x,v,A*x%3) for x,v in tuples((1,2),range(3))]
                                  +[(x,B*x%3,C*x%3) for x in (1,2)]))
    assert good==expected and len(good)==18
    print('projected masks: 7 of 18 none, 8 of 18',len(good))
    template = [(x,v,0) for x,v in tuples((1,2),range(3))]+[(1,0,1),(2,0,2)]
    rows = [(x,v,h,u) for x,v,h in template for u in range(3)]
    models = list(model(rows,'xvhu'))
    allowed = [choices for choices in tuples(range(3),repeat=8)
               if preserves(models,sum(1<<(23-3*i-u) for i,u in enumerate(choices)))]
    assert allowed==[tuple(a*x%3 for x,v,h in template) for a in range(3)]
    print('normalized lifts per additional coordinate',len(allowed))
    return good


def equality(good):
    rows = list(tuples((1,2),*([range(3)]*4)))
    models = list(model(rows,'xuvch'))
    total = 0
    for s in good:
        for U,C in tuples(range(3),repeat=2):
            mask = sum(1<<(161-rows.index((x,U*x%3,v,C*x%3,h))) for x,v,h in s)
            assert preserves(models,mask)
            total += 1
    print('layouts per choice of extra sign class',total)


check_boxes()
top()
for sign in (1,2):
    check_half(sign)
equality(layouts())
