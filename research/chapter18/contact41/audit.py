"""Ghost control for one word per outcome. Use only the negative window."""
from subprocess import check_output
import sys
sys.path.insert(0,"../contact38")
from law import val,mul,scale,sub,cube,hit


def negative(A,B):
    # E starts at relative 8748, so 13122 entries cover its cube.
    n=13122
    assert 4*n<2**16
    x,y=A[:n],B[:n]
    x2=mul(x,x,n)
    e=sub(scale(y,y[0]),x2)
    assert val(e)>=8748
    h=mul(mul(cube(x,n),x2,n),y,n)
    return hit(sub(h,cube(e[8748:],n),-1))


assert 78732*3**44<2**128 and 22*3**22<2**64
seen=set()
for line in open('eighteen.txt'):
    if line.startswith('['):break
    tail,tie,h,v=line.split()
    if (tie,h) in seen:continue
    seen.add((tie,h))
    w='111110'+tail
    result=check_output([sys.argv[1]],input=f'{w}\n',text=True)
    a,b=(bytes(map(int,r)) for r in result.split())
    assert val(a)==26244 and val(b)==52488
    k,c=negative(a[26244:52488],b[52488:])
    assert (183708+k,c)==(int(h),int(v))
    print(w,tie,h,v,flush=True)
assert len(seen)==11
