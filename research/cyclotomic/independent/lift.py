"""Weight two U_3 lift by a contracting moment recursion on level-96 edges."""
from fractions import Fraction as Q
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from vela.symbols import solve, path, TWIST


def mul(g, h):
    a,b,c,d=g
    e,f,l,m=h
    return a*e+b*l, a*f+b*m, c*e+d*l, c*f+d*m


def inv(g):
    a,b,c,d=g
    assert a*d-b*c == 1
    return d,-b,-c,a


def key(g):
    c,d=g[2:]
    def index(p,n):
        if c%p:
            return d*pow(c,-1,n)%n
        return n+c*pow(d,-1,n)%n
    return index(2,32),index(3,3)


def edges(a,b):
    h,k,r,s=0,1,1,0
    while b:
        q,y=divmod(a,b)
        h,k=k,h+q*k
        r,s=s,r+q*s
        sign=k*r-h*s
        assert abs(sign)==1
        yield (k,sign*h,s,sign*r)
        a,b=b,y


def reps():
    out={}
    queue=[(1,0,0,1)]
    for g in queue:
        if key(g) not in out:
            out[key(g)]=g
            for h in [(0,-1,1,0),(1,1,0,1)]:
                queue.append(mul(g,h))
    assert len(out)==192
    return out


def pieces(g,j,repset):
    a,b,c,d=g
    beta=(1,j,0,3)
    for num,den,sign in [(a,c,1),(b,d,-1)]:
        for e in edges(num+j*den,3*den):
            k=key(e)
            h=mul(mul(repset[k],inv(e)),beta)
            A,B,C,D=h
            assert A%3 and C%3==0 and D%3==0 and A*D-B*C==3
            yield sign,k,h


def matrices(h,n,mod):
    # coefficients in w=3z, powers of (b+d z)/(a+c z)
    a,b,c,d=h
    ai=pow(a,-1,mod)
    u,v,q=b*ai%mod, (d//3)*ai%mod, -(c//3)*ai%mod
    prev=[1]+[0]*n
    for _ in range(n):
        row=[u*prev[0]%mod]
        for k in range(1,n+1):
            row.append((u*prev[k]+v*prev[k-1]+q*row[-1])%mod)
        yield row
        prev=row


def moments(n):
    mod=3**n
    table=solve()
    def F(a,b):
        if b<0:
            a,b=-a,-b
        return sum(table[i] for i in path(a,b))
    states=reps()
    stride=n+1
    index={s:i*stride for i,s in enumerate(states)}
    sources=[]
    transforms={}
    x,y=[],[]
    for s,g in states.items():
        a,b,c,d=g
        x.extend([3*(F(a,c)-F(b,d))]+[0]*n)
        y.extend([F(3*b,d)-F(3*a,c)]+[0]*n)
        start=index[s]
        for j in range(3):
            for sign,k,h in pieces(g,j,states):
                if h not in transforms:
                    transforms[h]=list(matrices(h,n,mod))
                sources.append((start,index[k],sign,h))
    # Mass coordinates x0=3M(D), y0=-M(3D). Confirm U_eigen on every edge.
    for off in index.values():
        assert x[off]==-sum(sgn*y[j] for row,j,sgn,_ in sources if row==off)
        assert 3*y[off]==sum(sgn*x[j] for row,j,sgn,_ in sources if row==off)
    weights=[3**i for i in range(stride)]
    def step(data,div):
        z=[a*w//div for a,w in zip(data,weights*len(states))]
        ans=[0]*len(z)
        # A transformed input edge may contribute to many output edges.
        # Preserve every sign and multiplicity, and reset the cache on each step.
        images={}
        for off,j,sgn,h in sources:
            if (j,h) not in images:
                v=z[j:j+stride]
                images[j,h]=[sum(map(int.__mul__,v,row)) for row in transforms[h]]
            for t,value in enumerate(images[j,h],1):
                ans[off+t]+=sgn*value
        for off in index.values():
            for k in range(1,stride):
                data0=ans[off+k]
                ans[off+k]=(-data0 if div==1 else data0)%mod
        return ans
    for _ in range(n+1):
        yp=step(x,3)
        for off in index.values(): yp[off]=y[off]
        xp=step(yp,1)
        for off in index.values(): xp[off]=x[off]
        stable=(x==xp and y==yp)
        x,y=xp,yp
        if stable: break
    assert stable
    return states,index,x,y


def analytic(trits=27):
    if trits<1:
        raise ValueError("need positive precision")
    # k - 2 floor(log_3 k) can dip by one at the next power of 3.
    n=trits+3
    while True:
        floor=0
        while 3**(floor+1)<=n+1: floor+=1
        if n-2*floor-3>=trits: break
        n+=1
    states,index,x,y=moments(n)
    mod=3**n
    # On a unit disc integrate log(x)^2/(2 log(4)^2).
    def residue(q):
        return q.numerator*pow(q.denominator,-1,mod)%mod
    def log3(q):
        if residue(q)%3==2: q=-q
        v=residue(q)-1
        return residue(sum(Q((-1)**(i+1)*v**i,i) for i in range(1,2*n+1)))
    ell=log3(Q(4))
    out=[0,0]
    for u,chi in TWIST:
        g=(u,1,136,0) # endpoints only
        for j in range(3):
            unit=Q(u,136)
            if residue(unit+j)%3==0: continue
            # log((b+d*z)/(a+c*z)+unit) as a series in z
            for sign,s,(a,b,c,d) in pieces(g,j,states):
                v=unit+Q(b,a)
                r,t=(d+unit*c)/(b+unit*a),Q(c,a)
                coeff=[log3(v)]
                for i in range(1,n+1):
                    coeff.append(residue((-1)**(i+1)*(r**i-t**i)/i))
                assert all(c%3==0 for c in coeff)
                w=[sum(coeff[i]*coeff[k-i] for i in range(k+1))//9%mod for k in range(n+1)]
                off=index[s]
                out[0]-=sign*chi*sum(w[i]*y[off+i] for i in range(n+1))
                out[1]-=sign*chi*sum(w[i]*x[off+i] for i in range(n+1))
    factor=pow(16*(ell//3)**2,-1,mod)
    assert out[1]%3==0
    return out[0]*factor%3**trits, out[1]//3*factor%3**trits

if __name__=="__main__":
    print(analytic())
