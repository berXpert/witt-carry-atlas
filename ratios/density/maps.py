from fractions import Fraction as Q
from math import gcd
X,Y=Q(4,3),Q(2)
Z=Q(27,14)
blocks=['F1','F2','F3','F4','G3','G2','G1']
def f(k,p):
    return Q(16,9)+(p-Q(8,3))*Q(2,3*(2**k))
def value(name,p):
    k=int(name[1])
    y=f(k,p)
    return y if name[0]=='F' else 3/y
def suffix(name):
    return '0'+'10'*int(name[1])+'110101'+('1' if name[0]=='F' else '')
def step(w,d,e,name):
    p=Q(e,d)
    assert X<p<Y
    if name=='G1':assert p>Q(11,6)
    k=int(name[1])
    M=d*(2**k)
    t=8*(M-d)+3*e
    D,E=(54*M,12*t) if name[0]=='F' else (4*t,54*M)
    assert Q(E,D)==value(name,p) and X<Q(E,D)<Y
    return w+suffix(name),D,E
seed=('12',4,6)
def build(route):
    z=seed
    for name in route:z=step(*z,name)
    return z
if __name__=='__main__':
    for name in blocks[:-1]:print(*build([name]))
    for name in ['F1','F2','G1']:
        print(*build(['G2',name]))
    print(*build(['F1','F1']))
