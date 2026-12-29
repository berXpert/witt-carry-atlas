"""Sufficient graded transfer criterion on the four D6 parents."""
from precision import slots,Counter,sys
from parents import P
import parent
from predict import advance,quiet,row_back
from exact import save,decode
from precision import words,inputs,np


def silent(a,b,t=''):
    if t and quiet(a,b):
        yield t
    if len(t)<16:
        for p,q in ((1,1),(1,2),(2,1),(2,2)):
            yield from silent(*advance(a,b,p,q),t+str(p)+str(q))


def transport(x,t):
    s=x
    steps=[]
    m=729
    for p,q in zip(map(int,t[::2]),map(int,t[1::2])):
        s=(s-p)%3
        steps.append((p,q,s,m))
        m*=3
    A,B={0:-x,1:s},{0:s,1:x}
    bound=m//3
    for p,q,z,m in reversed(steps):
        for row,h in ((A,m//3),(B,m)):
            if row:
                bound=min(bound,h*3**min(row))
        A,B=row_back(A,B,p,q,z,x)
    k=min(set(A)|set(B))
    c=x*B.get(k,0)%3
    if not c or (A.get(k,0)+x*c)%3 or bound<=27*3**k:
        return None
    if (A.get(k+1,0)+B.get(k+1,0)-2*x*c)%3:
        return None
    return k,c


def check(R):
    for p in P:
        a,b=slots(p)
        data=Counter()
        x=a[0]
        tau=(2,1,1,2)[P.index(p)]
        assert parent.decode(x,tau,'')[0]*729==27
        key=save(*inputs(R,p,0))
        for n in (2,4,6,8,10):
            for t in words(n):
                u=parent.decode(x,tau,t)
                assert u==decode(key,p[9:]+t),(p,t,u,decode(key,p[9:]+t))
        samples={}
        for t in silent(a,b):
            value=transport(a[0],t)
            assert value
            k,c=value
            u,v,_=parent.decode(x,tau,t)
            assert u*729*3**(len(t)//2)==27*3**k and v==c*tau%3
            data[len(t),value]+=1
            samples.setdefault((len(t),value),t)
        if p==P[0]:
            for key,count in sorted(data.items(),key=str):
                print('parent',key,count,samples[key])
            reference=data
        assert data==reference
    # D11 matrix histories, all six inputs. Their first nine units
    # determine the key, then supply the remaining two units.
    keys=[]
    for e in '12':
        p='2111'+e+'212211'
        for z in range(3):
            keys.append((save(*inputs(R,p,z)),p[9:]))
    print('matrix histories',keys)
    for n in range(2,13,2):
        responses=[[] for _ in keys]
        for t in words(n):
            for row,(key,pre) in zip(responses,keys):
                row.append(decode(key,pre+t))
        classes=[]
        for v in responses:
            classes.append(responses.index(v))
        print('stop',11+n,classes)


if __name__=='__main__':
    check(np.fromfile(sys.argv[1],'u1').reshape(320,512,648))
