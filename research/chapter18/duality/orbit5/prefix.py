from functools import lru_cache
from rows import head, np, Counter
from scan import groups
from normalize import normalize


@lru_cache(None)
def table(i,j,n):
    order = 3
    while order<n:
        order *= 3
    exp = (np.arange(j,j+n)*pow(i,-1,order))%order
    return binoms(exp,n)


def binoms(exp,n):
    # Lucas by Frobenius.
    a=np.ones((n,n),dtype=np.int8)
    k=np.arange(n)
    while k.any():
        a *= np.array([[1,0,0],[1,1,0],[1,2,1]],dtype=np.int8)[exp[:,None]%3,k%3]
        a %= 3
        k//=3
        exp=exp//3
    return a


def motion(h,i,j):
    n=len(h)
    t=table(i,j,n)
    s=np.flatnonzero(h)
    # Only a generator moving an earlier slot can lower the running bound.
    stop=n
    for d in range((-i)%3,n,3):
        z=np.zeros(stop,dtype=np.int32)
        for k in s:
            if k+d>=stop:
                break
            p=z[k+d::d]
            p+=t[k,1:1+len(p)]*int(h[k])
        z[(-j)%3::3]=0
        hit=head(z%3)
        if hit:
            stop=hit[0]
    return stop


def norm(e,h,m,cut):
    i,a=head(e)
    j,b=head(h)
    assert i==j and i>=m
    r=(h-a*b*e)%3
    l,y=head(r)
    n=min(len(h)-l,cut)
    v=normalize(e[i:i+n],r[l:l+n],4*m+i,14*m+l)
    return v,l,4*m+i,14*m+l



def compare(data,m):
    # The normalized leading E monomial is even in all tested groups.
    todo=[]
    for sign in (1,-1):
        cases=[(w,z) for w,z,d,k,l in groups(data,m,sign) if d and k==l]
        print('after shift tests',m,sign,len(cases))
        todo.extend((w,z,sign) for w,z in cases)
    for cap in ((300,) if m==2187 else (1500,)):
        if not todo:
            break
        norms={}
        for w in sorted({q for w,z,_ in todo for q in (w,z)}):
            e,h=data[w][4:]
            v,r,i,j=norm(e,h,m,cap)
            assert i%2==0 and j%2==0
            first=motion(v,i,j)
            norms[w]=(v[:first],r)
        pending=[]
        hist=Counter()
        for w,z,sign in todo:
            a,r=norms[w]
            b,t=norms[z]
            assert t==r
            n=min(len(a),len(b))
            d=(a[:n]-b[:n])%3
            if sign<0:
                d[1-r%2::2]=(a[1-r%2:n:2]+b[1-r%2:n:2])%3
            if d.any():
                hist[sign,r+head(d)[0]]+=1
            else:
                pending.append((w,z,sign))
        print('cap',cap,'separated',sorted(hist.items()),'left',len(pending))
        if len(pending)==len(todo) and all(len(a)<cap for a,r in norms.values()):
            print('first pending',pending[:1])
            break
        todo=pending
    return todo
