"""Check the transport polynomial, parent gaps and decoder interface."""
from build23 import inputs,np,sys,words,slots,contact
from parents import P
from sparse import rows,depth
from contact23 import save,decode,table
from itertools import product


def operator(x,t,power,sign):
    s=x
    steps=[]
    for p,q in zip(map(int,t[::2]),map(int,t[1::2])):
        s=(s-p)%3
        steps.append((p*x*(1+q*s),q*s,p*x))
    a=np.array([2*x,s]+[0]*6)
    b=np.array([s,x]+[0]*6)
    U=lambda v:np.r_[0,v[:-1]]
    for i in reversed(range(len(steps))):
        if i==0:
            assert not a[:2].any() and not b[0]
        if i==1 and power==3:
            assert not a[0]
        u,v,w=steps[i]
        a,b=(u*a+U(a)+w*U(b))%3,(v*a+U(b))%3
    a[power:power+2]-=np.array([2*x,x])*sign
    b[power:power+2]-=np.array([x,x])*sign
    assert not (a[:power+1]%3).any() and not (b[:power+1]%3).any()
    if power==3:
        assert not a[4]%3 and not b[4]%3
    else:
        assert (a[3]+b[3])%3==0


def step(a,b,p,q,n):
    y=(b-p*np.convolve(a,a)[:len(b)])%3
    m=n//6
    X=np.zeros(n,int)
    X[::3]=a[:2*m]
    W=np.zeros(n,int)
    W[::3]=y[:2*m]
    d=np.convolve(X,a)[:4*m]
    X[2*m:]+=p*d-q*np.convolve(y,y)[:4*m]
    X[4*m:]+=np.convolve(d,a)[:2*m]
    W[4*m:]+=q*np.convolve(W,y)[:2*m]
    return X%3,W%3


def check(R):
    for i,p in enumerate(P):
        x=2-i//2
        for t in ('11211221','1111212111','1112212111','1211112121','1211112221','1212112121','1212112221'):
            power=3 if t.startswith('111') else 2
            if x==1:
                t=t.translate(str.maketrans('12','21'))
            operator(x,t,power,1 if len(t)==8 else -1)
        j=int(p[:9].translate(str.maketrans('12','01')),2)
        for row in set(map(bytes,R[:,j])):
            a,b=np.frombuffer(row,'u1').astype(int).reshape(2,324)
            a,b=step(a,b,*map(int,p[9:11]),486)
            # Padded values are used only below relative order 972.
            a,b=step(np.pad(a,(0,972)),np.pad(b,(0,972)),*map(int,p[11:]),1458)
            a,b=a[729:757],b[729:757]
            assert not a[:4].any() and not b[:4].any()
            c=x*(2*a+b)
            c[::3]+=x*(a[:10]+b[:10])
            assert not (c[:27]%3).any() and c[27]%3==(2,1,1,2)[i]
    print('parent gap and operator checks passed')
    for w,c in zip(('21111121121122221212111','22221221121122221212111'),(2,1)):
        a,b=inputs(R,w,1)
        u,v,j=decode(save(a,b,True),w[9:])
        assert (177147*u,v,378*j)==(4374,c,9+u)
    for p in words(9):
        A,B=inputs(R,p,0)
        for mode in (False,True):
            key=save(A,B,mode)
            old=contact.save(A,B)
            for t in ('11'*7,'12'*7,p[:7]+p[:7]):
                assert decode(key,t,True)==contact.decode(old,t,True)
                a,b=slots(p+t)
                value=decode(key,t)
                if not b[0]:
                    assert value=='nontie'
                else:
                    c=rows(a,b)[0]
                    d=depth(c)
                    if d is not None:
                        assert (value[0]*177147,value[1])==(-3**(11-d),c[d])
    print('decoder controls passed')


if __name__=='__main__':
    check(np.fromfile(sys.argv[1],'u1').reshape(320,512,648))
