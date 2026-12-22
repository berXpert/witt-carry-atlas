"""A lacunary vanishing test, checked against finite differences and raw rows."""
from math import comb
from pathlib import Path
from random import Random
import sys
from track import direct, track, powers

def endpoint(h,a,b):
    """a and b are indexed from 1. No row with index h or higher is used."""
    offsets = []
    k = 0
    while k < h:
        offsets.append(k)
        k = 3*k+1
    v = sum(k<h-1 for k in offsets)
    v += sum(a[h-k] for k in offsets if k)
    for k in offsets:
        for m in offsets:
            v -= k+m<h
            if k+m<h-1:
                v += b[h-1-k-m]
    return v%3

def dot(h,f):
    return sum((-1)**i*comb(h,i)*x for i,x in enumerate(f[:h+1]))%3

def update(k,f,c):
    head = f[0]+c+sum((-1)**i*comb(k,i)*f[i-1] for i in range(1,k+1))
    return [head%3]+[(a-b)%3 for a,b in zip(f[1:]+[0],f)]

def advance(h,f,a,b):
    g = update(h,f,int(h==1)-1-a)
    return g,update(h+1,g,1-b)+[0]

def synthetic():
    rng=Random(6456)
    for trial in range(6):
        a,b,f = {},{},[1,0]
        for h in range(1,124):
            assert endpoint(h,a,b)==(1-(h==1)-dot(h,f))%3
            a[h],b[h]=rng.randrange(3),rng.randrange(3)
            _,f=advance(h,f,a[h],b[h])
    print('Synthetic recurrence checks',6*123)

def raw_next(h,rows,b):
    # In the all-positive continuation use the negative sibling at 3h+3.
    get=track(h,rows,False)
    R=3**(3*h+1)
    def w(d):
        if d==R:
            return b-1
        return get(1,d//3)[1] if d%3==0 else 0
    # At offset R, combine the two cubes before asking for coefficients.
    k = get(2,-R//3)[0]
    knew = get(3,-R)[0]
    mix = -w(R)-get(2,0)[0]*w(0)-w(0)**2
    mix -= sum(get(2,-d)[0]*w(d) for d in powers(R//3))
    top = (w(R//3)-k*k+mix+knew*knew)%3
    return [top]+[get(3,d)[1] for d in powers(R//3)]

def run(folder,ghost,last):
    a,b,f={},{},[1,0]
    for h in range(1,last+1):
        r=3**(3*h-1)
        if h==1:
            rows=[direct(ghost,w,(n+2)*r)[n*r:] for w,n in
                  [('11111',2),('111112',4),('111111',4)]]
        else:
            rows=(folder/f'seed{h}').read_bytes().splitlines()
        assert f==[rows[1][r+d]-48 for d in powers(r//3)]
        e=endpoint(h,a,b)
        assert e==(1-(h==1)-dot(h,f))%3
        a[h]=rows[1][-1]-48
        b[h]=int((folder/f'b{h}').read_text())
        assert b[h] in range(3)
        g,fn=advance(h,f,a[h],b[h])
        assert fn==raw_next(h,rows,b[h])
        print('H',h,'endpoint',e,'a,b',a[h],b[h],'samples',f)
        f=fn
    e=endpoint(last+1,a,b)
    assert e==(1-dot(last+1,f))%3
    print('H',last+1,'endpoint',e,'samples',f)

if __name__=='__main__':
    synthetic()
    run(Path(sys.argv[1]),sys.argv[2],int(sys.argv[3]))
