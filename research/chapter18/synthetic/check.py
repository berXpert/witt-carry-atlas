"""Basis checks for the relative comparison in offsets from the window origins."""
from itertools import product

if not __debug__:
    raise RuntimeError("enable assertions")


def mul(u,v,w):
    out=[0]*w
    for i,a in enumerate(u):
        for j,b in enumerate(v[:w-i]):
            out[i+j]=(out[i+j]+a*b)%3
    return out


def inverse(u):
    v=[u[0]]
    for i in range(1,len(u)):
        v.append(-u[0]*sum(u[i-j]*a for j,a in enumerate(v))%3)
    assert mul(u,v,len(u))==[1]+[0]*(len(u)-1)
    return v


def rank(columns):
    piv={}
    for col in columns:
        for i,c in enumerate(col):
            if not c:continue
            if i not in piv:
                piv[i]=[x*c%3 for x in col]
                break
            col=[(x-c*y)%3 for x,y in zip(col,piv[i])]
    return len(piv)


def scale(c,v):
    return [c*a%3 for a in v]


def check(u,v,z,s,b):
    w=len(u)
    q=(w+2)//3
    I=[[int(i==j) for i in range(w)] for j in range(w)]
    lam=s*(1+b*s)%3
    # A second pair returns to -s, choosing a=-s and b=-s.
    mu=(-s)*(1+s*s)%3
    move=scale(lam,mul(u,inverse(v),w))
    nxt=scale(mu,mul(v,inverse(z),w))
    assert mul(move,nxt,w)==scale(lam*mu,mul(u,inverse(z),w))
    cubes=[scale(-s,I[i]) for i in range(0,w,3)]
    assert all(scale(lam,col)==scale(s*(-lam),I[3*j]) for j,col in enumerate(cubes))
    cols=[mul(u,e,w) for e in I]
    for j,col in enumerate(cols):
        h=mul(move,I[j],w)
        assert not any(h[:j]) and h[j]==lam*u[0]*v[0]%3
        assert mul(v,h,w)==scale(lam,col)
    for r in range(w+1):
        image=cubes+cols[r:]
        n=rank(image)
        assert len(image)-n==q-(r+2)//3
        assert w-n==r-(r+2)//3
        # Exactly the projected noncube slots survive.
        assert all(not col[i] for col in image for i in range(r) if i%3)
        if r<w:
            assert (rank(cubes+cols[r+1:]+[cols[r]])==rank(cubes+cols[r+1:]))==(r%3==0)
    return w+1


for M,w in ((9,3),(27,8),(243,30)):
    count=0
    for a,c,s,b in product((1,2),repeat=4):
        u=[a]+[(i*i+c)%3 for i in range(1,w)]
        v=[c]+[(a*i+1)%3 for i in range(1,w)]
        z=[2]+[i%3 for i in range(1,w)]
        assert w<=M//3 and 5*M+w<=17*M//3-1
        count+=check(u,v,z,s,b)
    print('scale',M,'width',w,'precision cases',count)
