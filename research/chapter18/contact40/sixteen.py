"""Cycle 39 pair induction in relative weights, including nonties."""
import sys
sys.path.insert(0,'../contact39')
from fourteen import add,mul,cube,pair,law
from itertools import product
from collections import Counter


def solve(digits):
    b,a,c,p,q=digits[:5]
    z=(b-a)%3
    s=(z-p)%3
    l=(a-c*z*z)%3
    X=[1,0,0,(l+p-q*s*s)%3,p*l*(1+q*s)%3]
    Y=[s,0,0,p*l%3,0]
    d=9
    for u,v in zip(digits[5::2],digits[6::2]):
        parent=bool(Y[0])
        X,Y=pair(X,Y,d,u,v)
        d*=3
    t=Y[0]
    if not t:return None
    e=add((t,Y),(-1,mul(X,X)))
    assert not any(e[:d//3])
    h=add((1,mul(mul(X,X),mul(cube(X,len(X)),Y))),(1,cube(e[d//3:],len(X))))
    for k,v in enumerate(h):
        if v:
            w=7*d+k
            return parent,w*36,v*(-b)**(w%2)%3
    return parent,270*d,0


if __name__=='__main__':
    for digits in product((1,2),repeat=9):
        assert solve(digits)==law(*digits)
    counts=Counter()
    for digits in product((1,2),repeat=11):
        result=solve(digits)
        if result:
            print(''.join(map(str,digits)),*result)
            counts[result[:2]]+=1
    print(sorted(counts.items()))
