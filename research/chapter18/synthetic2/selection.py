"""Cycle 33. Sign-selected decoders on the original mixed orbits."""
from itertools import product
from uniform import rank, signs, F
from sparse import points
from joint import mixed, trials


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))%3


def check_spaces():
    # Order the four variables by arc: g,h then q,p.
    vec = list(product(F,repeat=4))
    pure = [x for x in vec if not any(x[:2]) or not any(x[2:])]
    spaces = []
    for s in signs:
        normals = [(1,-c,-s,s*c) for c in F]
        W = [x for x in vec if rank(normals+[x]) == 2]
        assert len(W)==9 and sum(x in pure for x in W)==1
        assert rank([[1,c,c*c] for c in F])==3
        spaces.append([set(x for x in vec if not dot(x,n)) for n in vec[1:]
                       if next(i for i in n if i)==1 and all(not dot(w,n) for w in W)])
    counts = [0,0]
    for V,U in product(*spaces):
        K = V & U
        assert len(K)==9
        common_pure = set(pure) & K
        if len(common_pure)>1:
            assert len(common_pure)==5
            assert set(pure) & (V | U) == common_pure
            counts[0]+=1
        else:
            assert rank(list(set(pure) & V))==rank(list(set(pure) & U))==2
            counts[1]+=1
    assert counts==[4,12]
    print('rank-three pairs with and without common pure direction',*counts)


def designs(s,g,h,q,p):
    # Readings and the two linear combinations L and M of each design.
    yield (g,h,q,p), (g-s*q,s*p-h)
    L,M = g-s*q,s*p-h
    yield (L,h,p), (L,s*p-h)
    yield (L,M), (L,M)
    # Fixed mixed rows L+, M- and one sign-selected pure row.
    a,b = g-q,-p-h
    if s==1:
        yield (a,b,p), (a,b+2*p)
        yield (a+b,h,p), (a+b+p+h,p-h)
    else:
        yield (a,b,q), (a+2*q,b)
        yield (a+b,g,q), (g+q,a+b-g+q)


def check(s,g,h,q,p,c,u,label):
    for readings,(L,M) in designs(s,g,h,q,p):
        R = L+c*M
        assert len(readings) in (2,3,4)
        assert u*R%3 == R**2%3 == label


def replay():
    count = 0
    for row in points():
        s,r,h,q,p,c,u,v = (row[k] for k in 'srhqpcxv')
        check(s,r-row['a']-row['b'],h,q,p,c,u-row['z'],v)
        count += 1
    print(count,'restricted inputs')
    count = 0
    for s,u,b,v in product(signs,signs,F,(0,1)):
        E,Y = mixed(s)
        y = bytearray(Y)
        y[81],y[90],y[99] = u,b,(-s*u*v)%3
        for e,t in trials(E,bytes(y)):
            H = lambda i: e[3*i-1134]
            x,z,p,q = (t[i-324] for i in (405,407,414,423))
            check(s,H(423)-H(409)-H(411),H(414),q,p,-H(407),x-z,v)
            count += 1
    print(count,'transports, five designs, both decoders')


if __name__=='__main__':
    check_spaces()
    replay()
