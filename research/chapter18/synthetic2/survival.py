"""Projective evolution of the exact midpoint after the five-unit seed."""
from itertools import product
from runpy import run_path

seed = run_path('../mid35/verify.py')['from_seed']
pairs = list(product((1,2),repeat=2))
states = list(product(range(3),[(1,0),(0,1),(1,1),(2,1)]))


def index(l,z,x,y):
    return states.index((l*z%3,(x*y%3,1) if y else (1,0)))


def transfer():
    matrix=[]
    for z,(x,y) in states:
        row=[0]*12
        for p,q in pairs:
            w=(z-p)%3
            v=(y+p*x)%3
            u=((1+p)*x+q*w*v)%3
            if u or v:
                row[index(1,w,u,v)]+=1
        matrix.append(row)
    return matrix


def step(a,T):
    return [sum(x*y for x,y in zip(a,col)) for col in zip(*T)]


def direct(l,n):
    a=[0]*12
    for w in product(pairs,repeat=n):
        (_,Y),(x,y)=seed(l,1,w)
        if x or y:
            a[index(l,Y[0],x,y)]+=1
    return a


if __name__=='__main__':
    T=transfer()
    for row in T: print(*row)
    for l in (1,2):
        a=direct(l,2)
        print('seed',l,a)
        for n in range(2,8):
            assert a==direct(l,n)
            print(n,sum(a))
            a=step(a,T)
    b=[[int(i==j) for j in range(12)] for i in range(12)]
    for k in range(1,31):
        b=[step(a,T) for a in b]
        if min(map(min,b))>0:break
    print(k,min(map(min,b)))
    assert k==7 and min(map(min,b))==48
    # Every positive left eigenvector times T^100 is a positive
    # combination of its rows. Normalize and bound by the extremes.
    for _ in range(93):b=[step(a,T) for a in b]
    for label,fn in [('rho',lambda a:sum(step(a,T))),
                     ('z0',lambda a:sum(a[:4])),
                     ('z1',lambda a:sum(a[4:8])),
                     ('z2',lambda a:sum(a[8:]))]:
        scale=10**9
        lo=min(fn(a)*scale//sum(a) for a in b)
        hi=max(-(-fn(a)*scale//sum(a)) for a in b)
        print(label,lo,hi,'denominator',scale)
        assert hi-lo<=2
