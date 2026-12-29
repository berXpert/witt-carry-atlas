"""Positive controls, pairs written in application order."""
import sys
sys.path.insert(0,'k8')
from rotate import update,power,units,product
import numpy as np

if not __debug__:
    raise RuntimeError('enable assertions')


def blocks(b):
    stem=[(b,b),(3-b,b),(b,3-b)]
    return stem+[(3-b,3-b)],stem+[(3-b,b)]


def matrix(w,b):
    a=np.zeros((3,2,2),int)
    a[0]=np.eye(2,dtype=int)
    for p,q in w:
        b=(b+p)%3
        c=-q*b
        a=(np.array([[1,p],[0,1]])@a+
           np.array([[0,0],[c,p+c*p]])@np.concatenate([a[:1]*0,a[:2]]))%3
    return a


def rotate(b,m,t,h):
    u,v=blocks(b)
    n=power(m)
    assert t in units(t) and t<=m and 0<=h<n
    return v*h+u*t+v*(2*n-h-t)


def check():
    for b in (1,2):
        u,v=blocks(b)
        _,d,f=matrix(u,b)
        _,s,_=matrix(v,b)
        assert not (d@d%3).any() and np.trace(d@f)%3
        assert np.array_equal(s@s%3,np.eye(2))
        assert np.array([1,-b])@(s@d-d@s)@[b,1]%3
        assert np.array_equal(matrix(u,0),matrix(v,0))
        print(b,d.tolist(),f.tolist(),s.tolist())
        for t in (1,3,9,27):
            i=(3*t-1)//2
            m=i+4
            for c in (0,b):
                for a in range(3):
                    y=(c,)+tuple((j+a)%3 for j in range(m))
                    seen=[]
                    for h in range(9):
                        z=y
                        for p,q in rotate(b,m,t,h):
                            z=update(z,p,q)
                        if c==0:
                            assert y==z
                        else:
                            for k,w in enumerate(seen):
                                r=i+units(h-k)[0]
                                assert z[:r]==w[:r] and z[r]!=w[r]
                        seen.append(z)
    print('held identity and active variation verified')


if __name__=='__main__':
    check()
