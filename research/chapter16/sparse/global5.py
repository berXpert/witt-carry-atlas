from check import *

def add(v,w):
    a,b=v
    x,y=w
    c,z=~(a|b),~(x|y)
    return (a&z)|(x&c)|(b&y),(b&z)|(y&c)|(a&x)

def singles(T):
    S={(0,0)}
    for numeric,_ in T:
        p,m=numeric
        for v in (p,m,add(p,m),add(p,m[::-1])):
            S.add(v)
            S.add(v[::-1])
    return S

if __name__=='__main__':
    bands,obs=data(5,2187)
    assert len(bands[1])-len(bands[0])==1
    hot=prepare(bands,obs,True)
    assert all(deficit(hot,[k],1)==1 for k in range(2187))
    assert deficit(hot,[12,24],1)==0
    T=prepare(bands,obs,False)
    target=next(v for row in bands[1].pivots.values() if any(v:=reduce_vec(bands[0],*row)))
    S=singles(T)
    assert len(S)==12843
    R={add(target,v[::-1]) for v in S}
    assert not R&S
    for group in [S,R]:
        print(len(group))
        for a,b in group:
            print(a & (2**64-1),a>>64,b & (2**64-1),b>>64)
