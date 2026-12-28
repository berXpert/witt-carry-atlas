"""Compute with P=A6 as the variable, truncating after P^201."""
from itertools import product
from collections import Counter

def polynomial(*pairs):
    out=[0]*202
    for k,v in pairs: out[k]=v%3
    return {k:a for k,a in enumerate(out) if a}


def add(*terms):
    out={}
    for m,f in terms:
        for k,v in f.items():
            out[k]=(out.get(k,0)+m*v)%3
    return {k:v for k,v in out.items() if v}


def mul(*polys):
    out={0:1}
    for f in polys:
        g={}
        for i,a in out.items():
            for j,b in f.items():
                if i+j<=201:
                    g[i+j]=(g.get(i+j,0)+a*b)%3
        out=g
    return out


def law(b,a,c,p,q,i,j):
    z=(b-a)%3
    s=(z-p)%3
    t=(s-i)%3
    assert t
    l=(a-c*z*z)%3
    A=polynomial((9,1),(12,l+p-q*s*s),(13,p*l*(1+q*s)))
    B=polynomial((18,s),(21,p*l))
    U=add((1,B),(-i,mul(A,A)))
    X=add((1,mul(A,A,A)),(i,mul(A,A,A,A)),(-j,mul(U,U)))
    W=mul(U,U,U)
    E=add((t,W),(-1,mul(X,X)))
    H=add((1,mul(X,X,X,X,X,W)),(1,mul(E,E,E)))
    k=min(H)
    return k*36,H[k]*(-b)**(k%2)%3


if __name__=='__main__':
    counts=Counter()
    for digits in product((1,2),repeat=7):
        b,a,c,p,q,i,j=digits
        s=(b-a-p)%3
        if s==i:continue
        k,v=law(*digits)
        if not s:
            assert k==(7236 if b==c and i==j else 6804)
            assert v==b*(i if b==c else j)%3
        counts[bool(s),k]+=1
        print(''.join(map(str,digits)),k,v)
    print(sorted(counts.items()))
