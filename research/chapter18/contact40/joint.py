"""Compose the leading noncube terms and derivative quotient."""
import sys
sys.path.insert(0,'../contact38')
from controls import direct,rows
from law import hit,val,sub,mul
from sweep import step,flip


def ratio(H,E):
    a,b=(bytes((j*v)%3 for j,v in enumerate(X)) for X in (H,E))
    i=val(a)
    assert val(b)==i<324
    v=[]
    for k in range(324-i):
        v.append((a[i+k]-sum(v[r]*b[i+k-r] for r in range(k)))*b[i]%3)
    return i,bytes(v)


def data(w):
    a,b=rows(w,971)
    assert a[324]==2 and b[648]==1
    E=sub(b,mul(a,a,972))[648:]
    H=direct(w,162)
    k,r=ratio(H,E)
    return k,H[k:],r,E[k:]


def power(unit,k,n):
    p=[1]+[0]*(n-1)
    i=1
    while i<n and k:
        for _ in range(k%3):
            p=[sum(p[j-i*r]*unit[r] for r in range(min(len(unit),j//i+1)))%3 for j in range(n)]
        k//=3
        i*=3
    return p


def compose(X,d,U,n,project):
    R=[0]*n
    for j,x in enumerate(X[:n]):
        if x and (not project or (d+j)%3):
            for l,c in enumerate(power(U,d+j,n-j)):
                R[j+l]=(R[j+l]+x*c)%3
    return bytes(c if not project or (d+i)%3 else 0 for i,c in enumerate(R))


def search(src,tgt):
    k,H,R,_=src
    l,G,S,_=tgt
    assert k==l==191 and H[0]==G[0]==1
    assert all(not R[i] and not S[i] for i in range(119) if i%3)
    assert R[119]==S[119]==1
    d=2268+k
    n=len(R)
    shifts=[]
    for j,c in enumerate(R):
        if not c:continue
        a=1620+j
        b=1
        while a%3==0:
            b*=3
            a//=3
        shifts.append((j,b))
    depth=max((n-1-j)//b for j,b in shifts)
    goal=compose(G,d,[1],n,True)
    units=[[1]]
    for i in range(1,depth+1):
        m=min(n,min(j+b*(i+1) for j,b in shifts))
        units=[u+[a] for u in units for a in range(3)
               if compose(H,d,u+[a],i+1,True)==goal[:i+1]
               and compose(R,1620,u+[a],m,False)==S[:m]]
        print(i,len(units))
        if not units:break
    return units


def verify(w,z):
    k,H,R,E=data(w)
    l,G,S,F=data(z)
    assert k==l==188
    d=2268+k
    G=flip(G,d)
    F=flip(F,648+k)
    goal=compose(G,d,[1],len(H),True)
    X=compose(H,d,[1],len(H),True)
    seed=[0,1,2,2,0,1,0,2,1,1,0,0,0,0,0,2,1,1,0]
    U=bytes([1]+[0]*(len(X)-1))
    for i in range(1,len(X)):
        a=seed[i-1] if i<=len(seed) else (goal[i]-X[i])*X[0]*d%3
        X=step(X,d,i,a)
        U=step(U,1,i,a,False)
        assert X[i]==goal[i]
    print('unit',''.join(map(str,U)))
    for src,tgt,m in [(H,G,d),(E,F,648+k)]:
        assert compose(src,m,U,len(src),True)==compose(tgt,m,[1],len(src),True)
    for word in (w,z):
        print(word,direct(word,162)[0])
        for suffix in ('21','22'):
            k,c=hit(direct(word+suffix,486))
            print(suffix,6804+k,c)

if __name__=='__main__':
    assert not search(data('11111012211'),data('11122012212'))
    verify('00022221012212','011212012211')
