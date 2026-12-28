"""Direct integer-ghost controls at six, eight and ten units."""
from functools import lru_cache
from subprocess import check_output
from jets import *
from verify import head
import sys


@lru_cache(None)
def rows(w,n):
    result=check_output([sys.argv[1]],input=f'{w} {n} 2\n',text=True)
    a,b=(bytes(map(int,row)) for row in result.split())
    assert len(a)==len(b)==n+1
    return a,b


@lru_cache(None)
def H(w,m):
    A,B=rows(w,6*m-1)
    assert val(A)==2*m and val(B)==4*m
    return graph(A[2*m:4*m],B[4*m:],B[4*m])


def check(w):
    A,B=rows(w,647)
    X,_=rows(w+'0',647)
    Z,_=rows(w+'00',647)
    assert sub(X,A)==B
    a,b,r=parent(A,X,Z)
    t=H(w,54)
    assert t==graph(a[:108],b[:108],b[0])
    print(w,756+val(t),head(t))
    for q in (1,2):
        target=w+'1'+str(q)
        f=H(target,162)
        h,g=project(a,b,r,1,q)
        assert f==g
        print(target,2268+val(f),f[val(f)],2268+val(sub(f,h)))


a,b=('0'*n+'1111101' for n in (8,9))
assert H(a,18)==H(b,18)
for prefix in (a+'21',b+'21','122110121','122110122'):
    check(prefix)
for suffix,m in [('21',54),('2111',162),('2112',162)]:
    u,v=(H(w+suffix,m) for w in (a,b))
    print('split',suffix,14*m+val(sub(u,v)))
