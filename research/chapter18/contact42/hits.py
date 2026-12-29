import sys
sys.path.insert(0,'../contact38')
from law import parent,pair,mul,sub,cube,scale,val
from functools import lru_cache
from itertools import product
from collections import Counter

def power(X,m,n):
    if m==1:return X[:n]
    y=cube(power(X,m//3,(n+2)//3),n) if m>=3 else bytes([1])+bytes(n-1)
    for _ in range(m%3):y=mul(y,X[:n],n)
    return y

@lru_cache(None)
def hit(b,j,X,Y):
    u=sub(Y,mul(X,X,324),b)
    assert val(u)==108
    z=sub(cube(X,541),bytes(324)+scale(power(X,4,217),b),-1)
    z=sub(z,bytes(540)+bytes([u[108]**2%3]),j)
    # signed terms after stripping Z^189's order
    h=bytearray(13609)
    def add(d,k,c,x):
        for i,a in enumerate(x):h[d+i*k]=(h[d+i*k]+c*a)%3
    add(0,27,-b,power(u[108:],9,505))
    add(0,27,-b,power(z,7,505))
    add(8748,9,1,mul(power(z,15,541),power(u[108:],9,541),541))
    add(8748,9,-1,power(z,22,541))
    add(12636,3,1,mul(power(z,65,325),power(u[108:],3,325),325))
    add(13608,1,b,bytes([z[0]**2*u[108]%3]))
    return val(h),h[-1]

def read(path):
    with open(path,'rb') as f:
        for n in range(320):
            for w in product((1,2),repeat=5):
                for b,a,c in product((1,2),repeat=3):
                    rec=f.read(1944)
                    if b==c and a!=b:
                        A,B,R=parent(rec[:648],rec[648:1296],rec[1296:])
                        X,Y=pair(A,B,b,b,R)
                        yield n,w,b,X,Y
        assert not f.read()

if __name__=='__main__':
    counts=Counter()
    for n,w,b,X,Y in read(sys.argv[1]):
        for j in [1,2]:
            counts[b,j,hit(b,j,X,Y)]+=1
        if n==0 and w==(1,)*5:print(counts,flush=True)
    print(counts)
