"""Direct ghost controls. All widths are exclusive."""
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError('enable assertions')

arc=run_path(str(Path.cwd().parents[1]/'arcs/check.py'))
power=arc['power']
from subprocess import check_output
import sys

def ghost(w):
    rows=check_output([sys.argv[1]],input=f'{w} 4859 2\n'.encode()).split()
    return [list(map(int,row.decode())) for row in rows]
N=1944

def mul(a,b):
    return [(i-j-k)*2%3 for i,j,k in zip(power(add(a,b),2,3),power(a,2,3),power(b,2,3))]

def add(a,b,n=1):
    assert len(a)==len(b)
    return [(i+n*j)%3 for i,j in zip(a,b)]

def proj(a):
    return [x if i%3 else 0 for i,x in enumerate(a)]

def head(a):
    return next((i for i,z in enumerate(a) if z),len(a))

def row(a,b,P,Q,p,q):
    x=a[0]
    l=add(b,power(a,2,3),-P)
    c=l[0]
    s=(c-p)%3
    d=power(a,4,3)
    d=[z*P%3 for z in d]
    d=add(d,power(l,2,3),-Q)
    v=[0]*N
    for k in range(0,N,3):
        d[k]=(d[k]+a[486+k//3])%3
        v[k]=l[486+k//3]
    f=[Q*t%3 for t in power(l,4,3)]
    if q*s%3==1:
        e=[-p*t%3 for t in proj(d)]
        # The positive branch aligned difference through 1387 slots
        # past its head only uses f, since U-U0 starts at 1458.
        return d,v,f,e,None
    e=add(add([(-z)%3 for z in f],power(d,2,3),p-q),mul(v,d),q*p*x)
    return d,v,f,[x*z%3 for z in proj(e)],[p*z%3 for z in proj(d)]

def test(w,i,gap):
    m,n,P,Q,p,q=map(int,w[11:])
    C,G=ghost(w[:11])
    A,B=ghost(w[:13])
    a,b=A[1458:1458+N],B[2916:]
    x=a[0]
    y=(G[972]-m)%3
    c=(b[0]-P)%3
    s=(c-p)%3
    assert y==b[0] and x==C[486]
    delta=head(proj(C[486:]))
    j=head(proj(a))
    d,v,f,e,r=row(a,b,P,Q,p,q)
    alpha=P*x*(1+Q*c)%3
    beta=Q*c*P*x%3
    k=head(e)
    lam=m*x*(1+n*y)%3
    mu=n*y*m*x%3
    l1=(b[486]+P*x*a[486])%3
    gamma=P*Q*(x*l1+c*a[486])%3
    if q*s%3==1:
        assert (gamma*lam+Q*c*mu)*C[486+delta]%3==d[k]
        assert i==5832+k and k==972+delta and not alpha
        assert head(proj(f))==j and (1458+j-k)==gap
        assert (x*f[j])%3
        return print(w,i,'C',delta,'A',j,'gap',gap)
    assert i==7290+k and k==j==486+delta and alpha and head(r)==k
    rho=r[k]*e[k]%3
    eta=x*(-beta+2*(p-q)*d[0]*alpha+q*p*x*v[0]*alpha)%3
    assert eta and rho*eta%3==p*alpha%3
    diff=add(r,e,-rho)
    assert not any(diff[:k+486])
    assert head(diff)-k==gap
    D=(gamma+Q*c*mu*lam)%3
    F=Q*c*(P*a[486]+mu*lam)%3
    J=2*(p-q)*d[486]+q*p*x*v[486]
    theta=(alpha*F-beta*D-J*alpha**2)%3
    assert diff[j+486]*eta%3==p*x*theta*a[j]%3
    # Compare the actual error against D7 padding.
    d2,v2,f2,e2,r2=row(a[:1458]+[0]*486,
        b[:1458]+proj(b[1458:]),P,Q,p,q)
    assert add(r2,e2,-rho)==diff
    tail=[0]*1458+proj(a[1458:])
    assert e==add(e2,tail,eta) and r==add(r2,tail,p*alpha)
    if not c:
        assert gap==next(u for u in (486,648) if v[u])
        assert e==proj(mul(v,d)) and rho*v[0]%3==p
    print(w,i,'C',delta,'A',j,'c',c,'gap',gap)

for control in [('11121112111121222',7046,972),('12211211111121222',7054,972),
                ('12111112211121121',8036,486),('11121111121122111',8036,648),
                ('11112212211211111',8036,486),('12212111212222111',8074,648),
                ('12212222122111212',8074,486)]:
    test(*control)
