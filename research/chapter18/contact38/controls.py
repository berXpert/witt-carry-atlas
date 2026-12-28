from law import graph, pair, parent, val, sub, hit
from abstract import law
from subprocess import check_output
from functools import lru_cache
import sys
assert 2916*3**72<2**128 and 36*3**36<2**64

@lru_cache(None)
def rows(w,cap=647):
    r=check_output([sys.argv[1]],input=f'{w} {cap}\n',text=True)
    return tuple(bytes(map(int,t)) for t in r.split())


def direct(w,m):
    x,y=rows(w,6*m-1)
    assert val(x)==2*m and val(y)==4*m
    return graph(x[2*m:4*m],y[4*m:],y[4*m])


def check(w):
    P=w[:-2]
    A,B,R=parent(*(rows(P+'0'*k)[0] for k in range(3)))
    b,a,c,p,q=map(int,w[-5:])
    X,Y=pair(A,B,p,q,R)
    x,y=pair(A,B,p,q)
    h=None
    if Y[0]:
        h=direct(w,162)
        assert h==graph(X,Y,Y[0])
    for i in (1,2):
        if i==Y[0]:continue
        for j in (1,2):
            child=w+str(i)+str(j)
            H=direct(child,486)
            u,v=pair(X,Y,i,j)
            assert H[:648]==graph(u,v,v[0])[:648]
            U,V=pair(x,y,i,j)
            G=graph(U,V,V[0])
            d,t=hit(H)
            assert (6804+d,t)==law(b,a,c,p,q,i,j)
            delta=val(sub(H[:648],G[:648]))
            r=R[0]
            dy=i*X[0]*r%3
            dx=(r+(1+j*v[0])*dy)%3
            assert delta>=486 and (H[486]-G[486]-(X[0]-v[0])*dx-(X[0]+v[0])*dy)%3==0
            print(child,6804+d,t,6804+delta)
    return h


if __name__=='__main__':
    for a,b,proj in [('11111011111','11111011112',False),
                     ('11111012111','11111012212',False),
                     ('0'*20+'12221012112','0'*19+'12221012212',True)]:
        x,y=map(check,(a,b))
        if proj:
            x,y=(bytes(c if i%3 else 0 for i,c in enumerate(h)) for h in (x,y))
        print('parents',proj,2268+val(sub(x,y)),2268+val(x),2268+val(y))
    for suffix in ('11','12'):
        check('122110121'+suffix)
        check('122110122'+suffix)
    assert rows('1111101',71)[0][42]==2
    for w in ('11111012121','11111012221'):
        check(w)
        print('second order',w,val(rows(w,971)[1]))
