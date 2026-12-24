"""Independent first three log moments on residue discs. No curve points used."""
import sys
from functools import lru_cache
from sample import inputs
from points import signed
sys.path.insert(0,str(signed/"unit-tests"))
from logs import kernel, moments, pieces

n, m = 22, 3**15
width = ((n+1)**2 * m**3).bit_length()
mask = (1<<width)-1
scales = []
for i in range(1,17):
    p = 1
    while i%(3*p)==0:
        p *= 3
    scales.append((p,(-1)**(i+1)*pow(i//p,-1,m)))


@lru_cache(maxsize=65536)
def series(r):
    assert r%3 == 0
    return tuple((pow(r,i,m*p)//p)*q%m for i,(p,q) in enumerate(scales,1))


@lru_cache(maxsize=65536)
def logarithm(v):
    assert v%3
    return sum(series(((v if v%3==1 else -v)-1)%m))%m


def integrate(d,data):
    states,index,x,y = data
    D,weights = kernel(d)
    den = pow(D,-1,m)
    eps = dict(weights)[3]
    X,Y = [0]*3,[0]*3
    for u,chi in weights:
        for j in range(3):
            if (u*den+j)%3==0:
                continue
            for sign,key,(a,b,c,h) in pieces((u,1,D,0),j,states):
                inv = pow(a,-1,m)
                v = (u*den+b*inv)%m
                t = c*inv%m
                s = (h*D+u*c)*pow(b*D+u*a,-1,m)%m
                z = logarithm(v)
                for i,(l,k) in enumerate(zip(series(s),series(t)),1):
                    z |= ((l-k)%m) << (width*i)
                off = index[key]
                for power,digits in enumerate((z,z*z,z**3)):
                    a0 = b0 = 0
                    for k in range(off,off+n+1):
                        w = digits & mask
                        a0 += w*y[k]
                        b0 += w*x[k]
                        digits >>= width
                    X[power] -= sign*chi*a0
                    Y[power] -= sign*chi*eps*b0
    assert all(i%m==0 for i in X[:2]+Y[:2])
    assert X[2]%81 == Y[2]%243 == 0
    precision = 3**10
    scale = pow((4 if D==d else 8)*2*(logarithm(4)//3)**3,-1,precision)
    return [d, X[2]%m,Y[2]%m,X[2]//81*scale%precision,Y[2]//243*scale%precision]


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    data = moments(n)
    for d,_ in inputs():
        print(integrate(d,data),flush=True)
