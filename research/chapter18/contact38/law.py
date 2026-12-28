import sys
sys.path.insert(0,'../contact37')
from jets import graph,parent,sub,mul,cube,scale,val


def pair(A,B,p,q,R=b''):
    # For d=324 the missing input coefficients are zero-filled.
    # The graph then agrees only for its first 648 entries.
    assert len(A)==len(B) and len(A) in (216,324)
    d=108 if len(A)==216 else 324
    if d==324:
        A+=bytes(324)
        B+=bytes(324)
    a2=mul(A,A,2*d)
    U=sub(B,a2,p)
    a3=cube(A,d*3)
    x=sub(a3,bytes(d)+sub(scale(mul(a3,A,2*d),p),mul(U,U,2*d),q),-1)
    x=sub(x,bytes(2*d)+mul(a3,a2,d),-1)
    w=cube(U,d*3)
    w=sub(w,bytes(2*d)+scale(mul(w,U,d),q),-1)
    if R:
        x=sub(x,bytes(3*d-len(R))+R,-1)
    return x,w


def hit(h):
    k=val(h)
    return k, h[k] if k<len(h) else 0
