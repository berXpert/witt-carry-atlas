"""Recover the two seed certificates from fixed length-eight inputs."""
from pathlib import Path
from runpy import run_path
from forecast import neg
lib=run_path(str(Path(__file__).resolve().parents[1]/'amplify'/'check.py'))
rows,order,square,limit=[lib[k] for k in ('rows','order','square','limit')]
r=54
N=10*r

def pair(w):
    _,a,b=next(rows(len(w),N,{w}))
    return [list(p)+[0]*(N-len(p)) for p in (a,b)]

def plus(*args):
    return [sum(xs)%3 for xs in zip(*args,strict=True)]

def scale(a,c):return [(c*x)%3 for x in a]
def sq(a):return square(a,N)
def cube(a):return [a[i//3] if i%3==0 else 0 for i in range(N)]
def mul(a,b):return plus(sq(a),sq(b),scale(sq(plus(a,b)),-1))

def seed(z,c):
    u,_=pair(z[:-1])
    x,y=pair(z)
    # Evaluate the auxiliary coordinate via the zero-digit identity.
    h,j=pair(z+'0')
    assert h==plus(x,y)
    assert [order(p) for p in (u,x,y)]==[r,2*r,3*r]
    assert y[:4*r]==cube(u)[:4*r]
    assert plus(j,mul(mul(x,y),h))==plus(cube(x),cube(y))
    assert limit(z,1)>=18*r and limit(z[:-1],3)>=30*r
    x2=sq(x)
    m=order(plus(cube(x),scale(sq(y),c),mul(x2,y),scale(sq(x2),-c)))
    assert 7*r<m<9*r
    return m

def check():
    for z,c,a,b in [('12211111',1,426,411),('12221121',2,423,433)]:
        assert (seed(z,c),seed(neg(z),3-c))==(a,b)
        for i in range(1,len(z)+1):
            def edge(w):
                x,y=pair(w)
                return tuple(order(plus(y,scale(sq(x),-s))) for s in (1,2))
            p,q=edge(z[:i])
            P,Q=edge(neg(z[:i]))
            assert (p==q and P==Q) or (p,q)==(Q,P)
        print(z,a,b)

if __name__=='__main__':check()
