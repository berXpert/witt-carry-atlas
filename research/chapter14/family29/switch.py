"""Outward integer bounds for a solution of Booker--Browning (13), kappa=2."""
from fractions import Fraction as Q
from math import factorial

if not __debug__:
    raise RuntimeError("assertions required")

def ceil(a,b):
    return -(-a//b)

P = 10**32
N = 100000
D = 2000
K = 48


def exp_neg(w, upper):
    L = 2**50
    z = ceil(P*P*L,P*L+w) if upper else P-ceil(w,L)
    assert z>0
    for _ in range(50):
        z = ceil(z*z,P) if upper else z*z//P
    return z


def coefficients():
    lo,hi = [0]*K,[0]*K
    for i in range(8*D):
        x = 2*i+1  # midpoint x/(2D)
        # alternating Ein through 56 and 57
        l = u = 7*x*P//(2*D)
        assert (7*x*P)%(2*D)==0
        num,den = 2*P,1
        for j in range(1,58):
            num *= -x
            den *= (2*D)*j
            if j<=56:
                l += -num//(j*den)
            u += ceil(-num,j*den)
        assert 0<l<=u
        a,b = exp_neg(u,False),exp_neg(l,True)
        for j in range(K):
            lo[j] += a
            hi[j] += b
            a = a*x//(2*D*(j+1))
            b = ceil(b*x,2*D*(j+1))
    return lo,hi


def p(i):
    assert 4*N<=i<=7*N
    # Taylor in (7-t) on midpoint nodes, plus three analytic errors.
    a=b=0
    for j in reversed(range(K)):
        a = cl[j]+a*(7*N-i)//N
        b = cu[j]+ceil(b*(7*N-i),N)
    return a//D,ceil(b,D)+ceil(9*P,8*D*D)+ceil(P,2**32)+ceil(3**K*P,4**K)


def sigma():
    # Repeat the harmonic and series enclosure of C14.187.
    m = 2**20
    H = sum(P//k for k in range(1,m+1))
    log2 = sum(Q(2,k*3**k) for k in range(1,40,2))
    a = 2*(Q(H,P)-20*(log2+Q(2,41*3**41)*Q(9,8))-Q(1,m))
    b = 2*(Q(H+m,P)-20*log2)
    def taylor(t):
        return 8*sum(t**i/factorial(i) for i in range(25))
    assert 0<a<b<2
    assert Q(253776,10000)<taylor(a)<taylor(b)+16*Q(2**25,factorial(25))<Q(253779,10000)
    l = [10000*P*i*i//(N*N*253779) for i in range(2*N+1)]
    u = [ceil(10000*P*i*i,N*N*253776) for i in range(2*N+1)]
    for i in range(2*N,B):
        j=i+1
        l.append((j*j*l[i]-(2*i+1)*u[j-2*N])//(i*i))
        u.append(ceil(j*j*u[i]-(2*i+1)*l[i-2*N],i*i))
        assert 0<l[j]<=u[j]
    return l,u


def q(i):
    # q(i/N) times 3N^3
    return 3*i*(i-3*N)**2-8*N**3


def Pi(i):
    # p(t+1)/sigma(t) decreases
    l,u = p(i)
    left = Q(i*l,N*su[i])
    right = Q(i*u,N*sl[i])
    L=U=0
    for j in range(i-2*N,i+1,10):
        a,b=p(j+N)
        if j>i-2*N:
            L += P*a//su[j]
        if j<i:
            U += ceil(P*b,sl[j])
    return left+Q(20*L,N*P),right+Q(20*U,N*P)


def prefix():
    L,U = [0],[0]
    for j in range(A-2*N,B):
        L.append(L[-1]+P*P*q(j+N)//su[j+1])
        U.append(U[-1]+ceil(P*P*q(j+N+1),sl[j]))
    return L,U


def xi(i,j):
    assert A<=i<=j<=B
    l = Q(i*q(i)*P,N*su[j])-Q(2*(qu[i-A+2*N]-qu[j-A]),N*P)
    u = Q(j*q(j)*P,N*sl[i])-Q(2*(ql[j-A+2*N]-ql[i-A]),N*P)
    return l/(3*N**3),u/(3*N**3)


A,B = 535740,535820
sl,su=sigma()
cl,cu=coefficients()
ql,qu=prefix()
for i in (A,B):
    l,u=Pi(i)
    x,y=xi(i,i)
    a,b=p(i-N)
    assert x>0 and q(i-N)>0
    low=l+x*Q(a*3*N**3,P*q(i-N))-2
    high=u+y*Q(b*3*N**3,P*q(i-N))-2
    print('alpha grid index',i,'residual in millionths',low*10**6//1, -((-high*10**6)//1))
    assert high<0 if i==A else low>0

def integral(start,stop,upper):
    if upper:
        return Q(sum(ceil((k+1)*P*P,sl[k-N]) for k in range(start,stop)),P*N*N)
    return Q(sum(k*P*P//su[k+1-N] for k in range(start,stop)),P*N*N)

left = integral(426000,A-N,False)
right = integral(427000,B-N,True)
assert su[B]<P and 2*integral(426000,B,True)<Q(A,N)**2
print("tail integral at beta 4.26 above 1.03 and at 4.27 below 0.94")
assert left>Q(103,100) and right<Q(94,100)
for i in range(A,B):
    x,y=xi(i,i+1)
    low=x*Q(3*N*N*(i-N),2*q(i+1-N))
    high=y*Q(3*N*N*(i+1-N),2*q(i-N))
    assert right<Q(95,100)<low<=high<Q(99,100)<left
print("80 alpha cells verified, target integral between 0.95 and 0.99")
print("alpha in (5.3574,5.3582), beta in (4.26,4.27)")
