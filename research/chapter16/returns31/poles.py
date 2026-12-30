"""A nonzero minor with the row containing the leading pole of X."""
from pathlib import Path
from runpy import run_path
import sys

lib = run_path('research/chapter16/precursor28/check.py')
mul,mix,cube = [lib[t] for t in ('mul','mix','cube')]


def square_root_inverse(m,n):
    # Newton on f r² = 1 over F3 gives r <- f r³.
    r = bytes([1])
    while len(r)<n:
        length = min(n,3*len(r))
        r = mul(m,cube(r,length),length)
    return r


def rows(x,m):
    out = {}
    for i,c in enumerate(x):
        if c:
            d = m-2*i
            assert d>0
            v = 0
            while d%3==0:
                v += 1
                d //= 3
            col = out.setdefault(d,bytearray(v+1))
            col[v] = c
    return out


def independent(m,h,a,b):
    f = (m+1)//2
    assert len(a)>=f and len(b)+h>=2*m+f
    M = bytes(map(int,a[:f]))
    tau = int(b[0]) if h==2*m else 0
    J = mul(M,M,f) if tau else bytes(f)
    J = mix(bytes((-tau*x)%3 for x in J),bytes(map(int,b)),h-2*m,1,f)
    X = square_root_inverse(bytes(x*M[0]%3 for x in M),f)
    Y = mul(J,mul(cube(X,f),mul(X,X,f),f),f)
    x,y = rows(X,m),rows(Y,m)
    assert y
    key = m
    while key%3==0:
        key //= 3
    for k in x.keys() | y.keys():
        a,b,c,d = x[key],y.get(key,b''),x.get(k,b''),y.get(k,b'')
        n = max(len(a)+len(d),len(b)+len(c))
        if mul(a,d,n)!=mul(b,c,n):
            return True
    return False


if __name__=='__main__':
    if not __debug__ or len(sys.argv)!=2:
        raise SystemExit('Supply selected jets with assertions enabled')
    lines = Path(sys.argv[1]).read_text().splitlines()
    for line in lines:
        i,m,h,a,b = line.split()
        assert independent(int(m),int(h),a,b)
    print('independent entries',len(lines))
