"""Outward DHR check. Integers for t^2 F and t^2 f, rational final arithmetic."""
from fractions import Fraction as Q
from math import factorial
import sys

if not __debug__:
    raise RuntimeError("enable assertions")

def ceil(a,b):
    return -(-a//b)

# 8 exp(2 gamma), using H_m - log(m) - 1/m < gamma < H_m - log(m).
m = 2**20
p = 10**17
H = sum(p//k for k in range(1,m+1))
log2 = sum(Q(2, k*3**k) for k in range(1,40,2))
log2_hi = log2 + Q(2,41*3**41)*Q(9,8)
a = 2*(Q(H,p)-20*log2_hi-Q(1,m))
b = 2*(Q(H+m,p)-20*log2)

def taylor(t):
    return 8*sum(t**i/factorial(i) for i in range(25))

C0, C1 = 253776, 253779
assert 0 < a < b < 2
assert Q(C0,10000) < taylor(a) < taylor(b)+16*Q(2**25,factorial(25)) < Q(C1,10000)

n = int(sys.argv[1]) if len(sys.argv)>1 else 12000
assert n>=10000 and n%100==0
print("cells per unit",n)
# sigma bounds scaled by p.
sl = [10000*p*i*i//(n*n*C1) for i in range(2*n+1)]
su = [ceil(10000*p*i*i,n*n*C0) for i in range(2*n+1)]
for i in range(2*n,9*n):
    j = i+1
    sl.append((j*j*sl[i]-(j*j-i*i)*su[j-2*n])//(i*i))
    su.append(ceil(j*j*su[i]-(j*j-i*i)*sl[i-2*n],i*i))
    assert 0<sl[j]<=su[j]

# At t=i/n store p*i^2 times F(t) or f(t).
def enclose(left,right,end):
    L = [0]+[p*p*i*i//su[i] for i in range(1,left+1)]
    U = [0]+[ceil(p*p*i*i,sl[i]) for i in range(1,left+1)]
    l,u = [0],[0]
    for i in range(end):
        j = i+1
        dx = 2*i+1
        x,y = i-n,j-n
        l.append(l[i]+(dx*L[y]//(y*y) if 100*i>=427*n else 0))
        u.append(min(p*j*j,u[i]+(ceil(dx*U[x],x*x) if 100*i>=426*n else 0)))
        if l[j]>u[j]:
            return "f",j
        if i<left:
            continue
        low = L[i]+dx*l[x]//(x*x)
        high = U[i]+ceil(dx*u[y],y*y)
        if i<right:
            low = min(low,p*p*i*i//su[i])
            high = max(high,ceil(p*p*j*j,sl[i]))
        L.append(max(p*j*j,low))
        U.append(high)
        if L[j]>U[j]:
            return "F",j
    return U,l

lo,hi = 531*n//100,539*n//100
for A,B,target in [(hi,9*n,"f"),(426*n//100,lo,"F")]:
    label,j = enclose(A,B,9*n)
    assert label == target and j<=9*n
    print("excluded alpha range via",label,"at",Q(j,n))

F,f = enclose(lo,hi,11*n)
def penalty(V,h):
    assert V*n%1==h*n%1==0 and 0<h<V-1 and V>Q("4.27")
    v,d = int(V*n),int(h*n)
    assert f[v]>0
    # Upper rectangles with the kernel at the right and F at the left.
    integral = sum(ceil(F[i]*(i+1-d),i*i*(v-i-1)*(v-d)) for i in range(d,v-n))
    return Q(2*integral*v*v,f[v])

def upper(x):
    n = 1 + 10**8*x.numerator//x.denominator
    return f"{n//10**8}.{n%10**8:08d}"

def check(name,params):
    level,band,size,mu,V,h,z,R = map(Q,params.split())
    assert level<2 and level+band<Q("1.998") and level*mu>size
    assert level/V>z>=Q(".16") and level*(V-h)/V<Q("1.89")
    J = penalty(V,h)
    T = mu*V/(V-h)-1+J
    print(name,"threshold <",upper(T),"penalty <",upper(J),"cap",R)
    assert T<R
    return T,J

assert sum(range(2,10))==44 and sum(range(4,11,2))==28
assert sum(range(160,167,2))==652 and sum(range(162,169,2))==660
assert Q("16")-Q(".652")==Q("15.348")
assert Q("1.89")+Q(".02")<2
T,J = check("small","1.992 .0044 16 8.035 11 .60 .18 11")
assert T<Q("10.988") and J<Q("3.49")
for size,cap in [(8,8),(16,12)]:
    assert Q("3.49")+size*11/(Q("1.992")*Q("10.4")) < cap
check("narrow","1.3445 .6524 15.348 11.42 8 .53 .168 15")
check("narrow rough","1.3445 .6524 15.348 11.42 4.79 1.34 .28 22")
check("original","1.336 .660 16 11.98 4.77 1.30 .28 23")
