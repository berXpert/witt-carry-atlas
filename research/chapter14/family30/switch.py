"""Independent check of the two dimension-two DHR switch equations."""
from fractions import Fraction as F
from math import comb, factorial
if not __debug__:
    raise RuntimeError("enable assertions")

N = 20000
S = 10**18
A,B = 53574*N//10000,53582*N//10000

def up(a,b):
    return -(-a//b)

def moments():
    m = [F(1)]
    for j in range(20):
        m.append(2*sum(comb(j,i)*m[i]/(j-i+1) for i in range(j+1)))
    return m

def adjoint():
    # Laplace moments initialize [16,17], then integrate backwards.
    m = moments()
    l,u = [0]*(17*N+1),[0]*(17*N+1)
    for i in range(16*N,17*N+1):
        a=b=0
        for j in range(20,-1,-1):
            num = (-1)**j*S*m[j].numerator
            den = m[j].denominator
            if j<20:
                a = (a+num//den)*N//i
            b = up((b+up(num,den))*N,i)
        l[i],u[i] = a,b
    for i in range(16*N-1,4*N-1,-1):
        j=i+1
        l[i]=(i*l[j]+2*l[j+N])//j
        u[i]=up(i*u[j]+2*u[i+N],j)
        assert 0<l[i]<=u[i]
    return l,u


def normalizer():
    # H_m - log m - 1/(2m) has error <= 1/m^2 by trapezoids.
    m=2**16
    h=sum(S//i for i in range(1,m+1))
    log2=sum(F(2, (2*i+1)*3**(2*i+1)) for i in range(24))
    low=F(h,S)-16*(log2+F(3,3**49))-F(1,2*m)-F(1,m*m)
    high=F(h+m,S)-16*log2-F(1,2*m)+F(1,m*m)
    def series(g):
        return 8*sum((2*g)**i/factorial(i) for i in range(26))
    assert 0<low<high<1
    assert F('25.3777516')<series(low)<series(high)+F(16*2**26,factorial(26))<F('25.3777518')


def sigma():
    l=[S*10**7*i*i//(253777518*N*N) for i in range(2*N+1)]
    u=[up(S*10**7*i*i,253777516*N*N) for i in range(2*N+1)]
    # Trapezoids on the scaled derivative 2 sigma(t-2)/t^3.
    err=up(12*S,12*N**3)
    for i in range(2*N,B):
        j=i+1
        x,y=i-2*N,j-2*N
        a=l[i]*N*N//(i*i)-up(u[x]*N*N,i**3)-up(u[y]*N*N,j**3)-err
        b=up(u[i]*N*N,i*i)-l[x]*N*N//i**3-l[y]*N*N//j**3+err
        l.append(a*j*j//(N*N))
        u.append(up(b*j*j,N*N))
        assert 0<l[j]<=u[j]<S
    assert l[3*N]>S//4
    return l,u


def q(i):
    return 3*i*(i-3*N)**2-8*N**3


def residuals():
    # Enclose numerator integrals for the two adjoints on the same grid.
    def integral_terms(i):
        return pl[i+N]*S//su[i],up(pu[i+N]*S,sl[i]),q(i+N)*S*S//(3*N**3*su[i]),up(q(i+N)*S*S,3*N**3*sl[i])
    vals=[integral_terms(i) for i in range(A-2*N,B+1)]
    data=[sum(v[k] for v in vals[:2*N]) for k in range(4)]
    for i in range(A,B+1):
        j=i-A
        t=[2*x-vals[j][k]+vals[j+2*N][k] for k,x in enumerate(data)]
        a,b,c,d=[F(x,N*S) for x in t]
        err=F(40000,3*N**2)
        L=F(i*pl[i],N*su[i])+a-err
        U=F(i*pu[i],N*sl[i])+b+err
        X=F(i*q(i)*S,3*N**4*su[i])-d-err
        Y=F(i*q(i)*S,3*N**4*sl[i])-c+err
        assert 0<X<=Y and q(i-N)>0
        if i in (A,B):
            lo=L+X*F(3*N**3*pl[i-N],S*q(i-N))-2
            hi=U+Y*F(3*N**3*pu[i-N],S*q(i-N))-2
            print("residual (millionths)",i,lo*10**6//1,-((-hi*10**6)//1))
            assert hi<0 if i==A else lo>0
        yield X,Y
        data=[x-vals[j][k]+vals[j+2*N][k] for k,x in enumerate(data)]


normalizer()
pl,pu=adjoint()
sl,su=sigma()
bounds=list(residuals())
def integral(i,j):
    lo=sum(t*S*S//su[t+1-N] for t in range(i,j))
    hi=sum(up((t+1)*S*S,sl[t-N]) for t in range(i,j))
    return F(lo,N*N*S),F(hi,N*N*S)

start,end=426*N//100,427*N//100
small=integral(end,B-N)[1]
large=integral(start,A-N)[0]
assert 2*integral(start,B)[1]<F(A,N)**2
assert small<F('.94') and large>F('1.03')
for i,(x,y) in enumerate(bounds[:-1],A):
    # Xi increases throughout this interval.
    y = bounds[i-A+1][1]
    lo=x*F(3*N*N*(i-N),2*q(i+1-N))
    hi=y*F(3*N*N*(i+1-N),2*q(i-N))
    assert small<F('.94')<F('.95')<lo<=hi<F('.99')<F('1.03')<large
print("All 16 switch cells enclose the target strictly between .95 and .99")
