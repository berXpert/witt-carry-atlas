"""Cycle 32. Check the six normals, quotient possibilities and fixed maps."""
from itertools import product, combinations_with_replacement
from sparse import points, F, signs
from joint import mixed, trials

base = tuple(product(signs, F))
states = tuple(product(signs, F, signs))


def rank(cols):
    pivots = {}
    for col in cols:
        v = [x % 3 for x in col]
        for j in range(len(v)):
            if not v[j]:
                continue
            if j not in pivots:
                pivots[j] = [a*v[j] % 3 for a in v]
                break
            v = [(a-v[j]*b) % 3 for a,b in zip(v,pivots[j])]
    return len(pivots)


def normal(s,c):
    return (1, -s, s*c, -c)


def check_planes():
    rows = [normal(*k) for k in base]
    assert rank(rows) == 4
    assert rank([[a*b for a,b in combinations_with_replacement(row,2)]
                 for row in rows]) == 6
    # A pair of quotient coordinates is a two-plane in the span
    # of s,c,sc modulo constants. List all planes once by normal.
    nonzero = list(product(F,repeat=3))[1:]
    planes = passed = 0
    for n in nonzero:
        if next(x for x in n if x) != 1:
            continue
        planes += 1
        plane = [v for v in nonzero if sum(a*b for a,b in zip(n,v)) % 3 == 0]
        i = plane[0]
        j = next(v for v in plane if rank([i,v]) == 2)
        def values(v):
            return [(v[0]*s+v[1]*c+v[2]*s*c) % 3 for s,c in base]
        if len(set(zip(values(i),values(j)))) != 6:
            continue
        passed += 1
        assert n in [(0,1,0),(0,0,1)]
        # Normalize d to c or sc. The missing direction is sd.
        d = [c if n[2] else s*c for s,c,u in states]
        for scale in signs:
            v = [u+scale*s*a for (s,c,u),a in zip(states,d)]
            inputs = [[1]*12, [s for s,c,u in states], d, v]
            quad = [[a*b for a,b in zip(x,y)]
                    for x,y in combinations_with_replacement(inputs,2)]
            target = [u*a for (s,c,u),a in zip(states,d)]
            assert rank(quad+[target]) == rank(quad)+1
    assert (planes,passed) == (13,2)
    print(planes,'planes,',passed,'injective, neither supports the cubic')


def recover(s,g,q,p,h,c,z,u,C):
    assert z % 3 == -s*c % 3
    R = g-s*q-z*p-c*h
    x = u+z
    assert (C-c*c)%3 == 0
    alt = (x+s*c)*g-(s*x+c)*q+(x*x-1-C)*p-(x*c+s*C)*h
    assert alt%3 == u*R%3
    return R**2 % 3, u*R % 3


def check_maps():
    count = 0
    for row in points():
        s,g,q,p,h,c,z,u = (row[k] for k in 'srqphczx')
        assert recover(s,g-row['a']-row['b'],q,p,h,c,z,u-z,row['C']) == (row['v'],)*2
        count += 1
    print(count,'restricted-family readings')
    count = 0
    for s,u,b,label in product(signs,signs,F,(0,1)):
        E,Y = mixed(s)
        y = bytearray(Y)
        y[81],y[90],y[99] = u,b,(-s*u*label)%3
        for e,t in trials(E,bytes(y)):
            H = lambda i: e[3*i-1134]
            x,z,p,q = (t[i-324] for i in (405,407,414,423))
            assert -t[406-324] % 3 == s
            assert recover(s,H(423)-H(409)-H(411),q,p,H(414),-H(407),z,x-z,1-H(408)) == (label,label)
            count += 1
    print(count,'transported readings')


if __name__ == '__main__':
    check_planes()
    check_maps()
