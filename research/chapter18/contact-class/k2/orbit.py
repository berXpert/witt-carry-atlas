"""Simultaneous tangent orbit tests on five units."""
from projection import graph, visible, predict, depth
from replay import mul, plus, cube
from itertools import product


def subst(h,unit,L):
    out = {}
    for i,v in h:
        if i%3==0:
            continue
        n = i
        p = {i:v}
        a = unit
        while n:
            for _ in range(n%3):
                p = mul(p,a,L)
            n //= 3
            a = cube(a,L)
        out = plus((1,out),(1,p))
    return visible(out)


def solve(u,v):
    rows = [(visible(a),visible(b),L) for a,b,L in
            zip(graph(u)[2:4],graph(v)[2:4],(54,144))]
    if any(a[:1]!=b[:1] for a,b,L in rows):
        return
    units = [{0:1}]
    for d in range(1,max([L-a[0][0] for a,b,L in rows if a]+[0])):
        new = []
        for unit,c in product(units,range(3)):
            f = unit.copy()
            if c:
                f[d]=c
            if all(subst(a,f,min(L,a[0][0]+d+1))==
                   tuple(t for t in b if t[0]<=a[0][0]+d) for a,b,L in rows if a):
                new.append(f)
        units = new
        if not units:
            return
    return units[0]


def test():
    words = ['0'*z+p for p in predict.words(5) if predict.slots(p)[1][0]
             for z in range(5)]
    f = {0:1,1:2,3:1,6:2,7:1}
    a,b = graph('12112'),graph('12212')
    assert a[:2]==b[:2] and depth('12112')!=depth('12212')
    assert subst(a[3].items(),f,144)==visible(b[3])
    assert solve('12112','12212') is None
    print('graph tangent witness',f,visible(b[3]))
    for i,u in enumerate(words):
        for v in words[:i]:
            if graph(u)[:2]!=graph(v)[:2] or depth(u)==depth(v):
                continue
            f = solve(u,v)
            if f:
                for a,b,L in zip(graph(u)[2:4],graph(v)[2:4],(54,144)):
                    assert subst(a.items(),f,L)==visible(b)
                print(u,v,graph(u)[:2],depth(u),depth(v),f)
                for w in (u,v):
                    print(w,*(visible(a) for a in graph(w)[2:4]))
                return
    print('joint tangent collisions of unequal depth: none')


if __name__=='__main__':
    test()
