"""Carry one ternary place into the next nonempty group."""
import sys
sys.path.insert(0,'k8')
import rotate
from rotate import units

if not __debug__:
    raise RuntimeError('enable assertions')


def pieces(i):
    s=''
    while i:
        s=str(i%3)+s
        i//=3
    h=carry=0
    while h<len(s):
        end=min(len(s),h+2**(h//2))
        t=int(s[h:end],3)*3**(len(s)-end)
        h=end
        if t or carry:
            d=t+carry
            carry=0 if d%2 else 3**(len(s)-end)
            yield d-carry
    if carry:
        yield carry


def audit():
    examples=[]
    for i in range(1,10001):
        c=list(pieces(i))
        assert sum(c)==i and all(d>0 and d%2 for d in c)
        assert all(3*min(c[:j+1])>sum(c[j:]) for j in range(len(c)))
        if c!=sorted(c,reverse=True) and not examples:
            examples.append((i,c))
    print('first increase',examples)
    assert list(pieces(8))==[3,5]
    for b in (1,2):
        for c in (0,b):
            for u in range(3):
                y=(c,)+tuple((i+u)%3 for i in range(11))
                seen=[]
                for h in range(9):
                    z=y
                    for k in rotate.rotate(11,8,h):
                        z=rotate.step(z,b,k)
                    if c==0:
                        assert z==y
                    else:
                        for j,v in enumerate(seen):
                            d=8+units(h-j)[0]
                            assert v[:d]==z[:d] and v[d]!=z[d]
                    seen.append(z)
    print('anchor 8, width 11 passes')
    for r in range(1,11):
        i=(3**(r+1)-1)//2
        print('all ones',i,list(pieces(i)),len(rotate.rotate(i+1,i,0)))
    for m in range(2,8):
        rotate.test(m)


if __name__=='__main__':
    rotate.chunks=pieces
    audit()
