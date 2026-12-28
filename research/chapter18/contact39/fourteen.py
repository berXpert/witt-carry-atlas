"""Truncated formal series in P=A6, unit of weight 36."""
from itertools import product
from collections import Counter

def add(*terms):
    return [sum(c*x[i] for c,x in terms)%3 for i in range(len(terms[0][1]))]


def mul(a,b):
    return [sum(a[j]*b[i-j] for j in range(i+1))%3 for i in range(len(a))]


def cube(a,n):
    g=[0]*n
    for k in range(0,n,3):
        g[k]=a[k//3]
    return g


def pair(x,y,d,p,q):
    u=add((1,y),(-p,mul(x,x)))
    m=(3*d+1)//2
    correction=add((p,mul(x,cube(x,len(x)))),(-q,mul(u,u)))
    return add((1,cube(x,m)),(1,[0]*d+correction)),cube(u,m)


def law(b,a,c,p,q,i,j,f,g):
    z=(b-a)%3
    s=(z-p)%3
    l=(a-c*z*z)%3
    X=[1,0,0,(l+p-q*s*s)%3,p*l*(1+q*s)%3]
    Y=[s,0,0,p*l%3,0]
    A,B=pair(X,Y,9,i,j)
    U,V=pair(A,B,27,f,g)
    t=V[0]
    if not t:return None
    e=add((t,V),(-1,mul(U,U)))
    assert not any(e[:27])
    h=add((1,mul(mul(U,U),mul(cube(U,41),V))),(1,cube(e[27:],41)))
    for k,v in enumerate(h):
        if v:
            w=567+k
            return bool(B[0]),w*36,v*(-b)**(w%2)%3
    return bool(B[0]),21870,0

if __name__=='__main__':
    counts=Counter()
    for word in product((1,2),repeat=9):
        answer=law(*word)
        if answer:
            print(''.join(map(str,word)),*answer)
            counts[answer[:2]]+=1
    print(sorted(counts.items()))
