"""Rational descent for 4 < x = 3e/d <= 6. Exact arithmetic only."""
from fractions import Fraction as Q

def core(v):
    for p in (2,3):
        while v%p==0:
            v//=p
    return v

def affine(x):
    assert 4<x<6 and 3*x!=16
    b,t=('F',16-3*x) if 3*x<16 else ('E',18-3*x)
    h=0
    while t<2:
        t*=2
        h+=1
    assert 2<=t<4
    return 8-t,(b,h+(b=='F'))

def escape(loop):
    """Find an exit using one or two reciprocal choices on the cycle."""
    b=loop[0].denominator
    assert b==core(b)>1
    for i,z in enumerate(loop):
        if 2*z>9 and core(z.numerator)<b:
            return i,[('R',0)],27/z
    assert all(z.numerator%8==4 for z in loop)
    for i,z in enumerate(loop):
        if 3*z<=16:continue
        path=[('R',0)]
        y=27/z
        for _ in range(22):
            if y==6 or 3*y==16:return i,path,y
            if 2*y>9 and core(y.numerator)<b:
                return i,path+[('R',0)],27/y
            y,edge=affine(y)
            path.append(edge)
    raise AssertionError(loop)

def inverse(x):
    x=Q(x)
    assert 4<x<=6
    out=[]
    seen={}
    while x!=6:
        if 3*x==16:
            x=27/x
            out.append(('R',0))
            seen={}
        elif x in seen:
            start=seen[x]
            loop=list(seen)[list(seen).index(x):]
            i,extra,x=escape(loop)
            del out[start+i:]
            out.extend(extra)
            seen={}
        elif 2*x>9 and core(x.numerator)<core(x.denominator):
            x=27/x
            out.append(('R',0))
            seen={}
        else:
            seen[x]=len(out)
            x,edge=affine(x)
            out.append(edge)
    # A reciprocal operation changes just the last block. It is an involution.
    path=[]
    switch={'F':'G','G':'F','E':'D','D':'E'}
    for b,k in reversed(out):
        if b=='R':
            a,j=path.pop()
            path.append((switch[a],j))
        else:
            path.append((b,k))
    return path
