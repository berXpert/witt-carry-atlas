"""Construct an adjustment on b, fixing the entire zero fiber through m."""
from itertools import product
import sys
sys.path.insert(0,'k4')
from future import update

if not __debug__:
    raise RuntimeError('enable assertions')


def order(d,i):
    n=1
    while n*i<=d:
        n*=3
    return n


def pulse(d,kind):
    if d==1:
        return 'UVV' if kind=='E' else 'UV'
    i=min(range(2 if d%2 else 1,d,2),key=lambda t:abs(d-2*t))
    j=d-i
    a=pulse(i,'H' if d%2 else 'E')
    b=pulse(j,kind if d%2 else 'F')
    return a+b+a*(order(d,i)-1)+b*(order(d,j)-1)


def word(m,d,b):
    w=pulse(d,'E' if d%2 else 'H')
    assert len(w)%order(d,1)==0
    w+='U'*(-len(w)%order(m,1))
    return ''.join(f'{3-b}1{b}{1 if c=="U" else 2}' for c in w)


def test(m):
    points=list(product(range(3),repeat=m+1))
    maps={(p,q):{r:update(r,p,q) for r in points} for p,q in product((1,2),repeat=2)}
    for b in (1,2):
        lengths=[]
        for d in range(1,m+1):
            w=word(m,d,b)
            lengths.append(len(w)//2)
            delta=set()
            for r in points:
                if r[0] not in (0,b):
                    continue
                v=r
                for p,q in zip(w[::2],w[1::2]):
                    v=maps[int(p),int(q)][v]
                if not r[0]:
                    assert v==r
                else:
                    assert v[:d]==r[:d]
                    delta.add((v[d]-r[d])%3)
            assert len(delta)==1 and 0 not in delta
        print(m,b,lengths)


if __name__=='__main__':
    for m in range(1,6):
        test(m)
