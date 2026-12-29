"""Check positive sandwiches with exact bit-sliced products."""
import sys
from itertools import product
sys.path.insert(0,'../mid46')
from check46 import matrix,recursive,times,diff,H,K,Z
S=(0,1,1,0)
basis=(H,K,S)
def span(ls):
    space={Z}
    for x in ls:
        for _ in range(2):
            space.update(tuple((a+b)%3 for a,b in zip(z,x)) for z in tuple(space))
    return space
from functools import lru_cache
# Pack 81 coefficients into base 4096. Two entry products add
# at most 2*81*4 at a coefficient, so there is no carry.
def pack(X):
    return tuple(sum((r[j]%3)<<(12*i) for i,r in enumerate(X)) for j in range(4))
def unpack(M):
    return [tuple(((a>>(12*i))&4095)%3 for a in M) for i in range(81)]
@lru_cache(None)
def mul(X,Y):
    a,b,c,d=X
    e,f,g,h=Y
    return pack(unpack((a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)))
@lru_cache(None)
def power(X,n):
    if n==1:return X
    Y=power(X,n//2)
    Z=mul(Y,Y)
    return Z if n%2==0 else mul(Z,X)
def lift(X,U,n):
    return mul(mul(X,U),power(X,n-1))
@lru_cache(None)
def jet(w):
    return pack(matrix(w,80))
def test():
    count=0
    for k in range(3,73,3):
        digits=[(k//p)%3*p for p in (27,9,3) if (k//p)%3]
        outputs=set()
        for d in range(3,6):
            changes=set()
            for A,(B,C) in zip(basis,('KS','HS','HK')):
                u,v=recursive.pulse(B,1),recursive.pulse(C,d-1)
                for choices in product('HK',repeat=len(digits)):
                    # Common inverse through degree 2 for the second option.
                    correction=u*2+v*2
                    x,y=jet(v+u+correction),jet(u+v+correction)
                    assert unpack(x)[:3]==unpack(y)[:3]==[(1,0,0,1),Z,Z]
                    D=A
                    for i,(j,t) in enumerate(zip(digits,choices)):
                        U=recursive.pulse(t,j)
                        D=diff(times(D,H if t=='H' else K),times(H if t=='H' else K,D))
                        n=27 if i==0 else 3
                        x,y=lift(x,jet(U),n),lift(y,jet(U),n)
                    X,Y=unpack(x),unpack(y)
                    assert X[:k+d]==Y[:k+d]
                    assert diff(X[k+d],Y[k+d])==D
                    changes.add(D)
                    count+=1
            assert span(changes)==span(basis)
            outputs.add(k+d)
        print('anchor',k,'digits',*digits,'degrees',*sorted(outputs))
    print('checked',count)
test()
