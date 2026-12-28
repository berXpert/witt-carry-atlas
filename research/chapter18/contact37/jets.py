"""Stripped input and output arrays, with the first coefficient at index zero."""
from itertools import product
from runpy import run_path
from collections import Counter
lib=run_path('../contact36/census.py')
sub,scale,val,mul,cube=(lib[k] for k in ('sub','scale','val','mul','cube'))


def parent(a,u,v):
    b=sub(u,a)
    assert val(a)==108 and val(b)>=216
    c=sub(v,u)
    r=sub(sub(c,mul(mul(a,b,648),u,648),-1),cube(a,648))
    assert val(r)==486
    return a[108:324],b[216:432],r[486:]


def graph(X,W,s):
    n=len(X)
    e=sub(scale(W,s),mul(X,X,n))
    assert val(e)>=n//3
    x3=cube(X,n)
    h=mul(mul(x3,mul(X,X,n),n),W,n)
    return sub(h,cube(e[n//3:],n),-1)


def project(A,B,R,p,q):
    a2=mul(A,A,216)
    U=sub(B,a2,p)
    s=U[0]
    assert s
    a3=cube(A,324)
    x=sub(a3,bytes(108)+sub(scale(mul(a3,A,216),p),mul(U,U,216),q),-1)
    x=sub(x,bytes(216)+mul(a3,a2,108),-1)
    w=cube(U,324)
    w=sub(w,bytes(216)+scale(mul(w,U,108),q),-1)
    h=graph(x,w,s)
    y=sub(x,bytes(162)+R,-1)
    f=graph(y,w,s)
    return h,f
