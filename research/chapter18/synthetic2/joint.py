"""Joint cubic on the mixed orbits, using absolute degrees."""
from itertools import product
from prefix import mixed, step


def label(s,e,y):
    H = lambda i: e[3*i-1134]
    x,z,p,q = (y[i-324] for i in (405,407,414,423))
    c = -H(407)
    g = H(423)-H(409)-H(411)
    return (x-z)*(g-s*q-z*p-c*H(414))%3


def move(e,y,h,c):
    return step(e,1134,h,c),step(y,324,h,c)


def trials(e,y):
    for coeffs in product(range(3),repeat=5):
        a,b = e,y
        for h,c in enumerate(coeffs,1):
            a,b = move(a,b,h,c)
        yield a,b
    for h in range(6,18):
        for c in (1,2):
            yield move(e,y,h,c)


if __name__=='__main__':
    count = 0
    for s,u,b,v in product((1,2),(1,2),range(3),(0,1)):
        E,Z = mixed(s)
        y = bytearray(Z)
        y[81],y[90],y[99] = u,b,(-s*u*v)%3
        for a,t in trials(E,bytes(y)):
            assert label(s,a,t)==v
            count += 1
    print(count,'joint readings, labels 0 and 1 on both signs')
