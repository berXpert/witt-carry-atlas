"""Independent local square expansion using ordinary degrees and integer ghosts."""
from pathlib import Path
exec(Path('window.py').read_text().split('with open(sys')[0])
from boundary import form

def square(M,L,x):
    # Positive entries only. Two midpoint factors start at the excluded bound.
    entries={M-M//3**i:v for i,v in enumerate(L) if i and v}
    out=Counter()
    for j,v in entries.items():
        for k,w in entries.items():out[j+k]+=v*w
        for k,w in enumerate(x):out[M+j+k]+=2*v*w
    return out

@lru_cache(100)
def stage(u,X,Y):
    A,B=row(u[:-2])
    a,b=u[-2:]
    l=A[0]
    z=(B[0]-a)%3
    M=3**(len(A)-1)
    T=[v+a*l*t for t,v in zip(A,B)]
    R=[v+a*l*t for t,v in zip(X,Y)]
    S=square(M,A,X)
    W=square(M,T,R)
    ex=[-b*(W[M+j]+z*a*S[M+j])%3 for j in range(M)]
    return ex,S,R

def check(w,s,k,pair):
    u=tuple(int(i)*s%3 for i in w)
    X,Y=[tuple(v*s%3 for v in t) for t in pair]
    x,y,h,_,tags=form(w,s,k)
    p,q=u[15:17]
    z=(row(u[:15])[1][0]-p)%3
    l=3-u[0]
    ex,S,R=stage(u[:17],X,Y)
    if h==7:
        # Only X up to 728 is available. Later coefficients cancel
        # against the second error after the route weights are applied.
        xx=tuple(((X[i//3] if i%3==0 else 0)+ex[i]+
                  (p*l*X[i]+q*z*R[i] if i<len(X) else q*z*Y[i]))%3
                 for i in range(2187))
        yy=tuple(R[i//3]%3 if i%3==0 else 0 for i in range(2187))
        ex2=stage(u[:19],xx,yy)[0]
    out=[]
    for j in range(1458,2187):
        v=0
        for poly,arr in ((x,X),(y,Y)):
            for i in range(h,20):
                d=3**(i-h+1)
                if int(poly[i]) and (4374+j)%d==0:v+=int(poly[i])*arr[(4374+j)//d]
        for i,kind,r in tags:
            if i==2:v+=r*ex2[4374+j]
            elif kind:
                if j%3==0:v-=r*p*S[2187+(4374+j)//3]
                v+=r*q*z*((R[j] if j<len(X) else Y[j])-p*S[2187+j])
            elif j%3==0:v+=r*ex[(4374+j)//3]
        out.append(v*s%3)
    return bytes(out)

with open(sys.argv[1]) as f:
    raw={key:pair for z,key,pair in map(read,f)}
n=0
for line in Path('../cost40/pending.txt').read_text().splitlines():
    w,s,k,_,rec=line.split()
    key=int(w[:11].translate(str.maketrans('12','01')),2),w[11:15]
    pair=raw[key]
    assert check(w,int(s),int(k),pair)==series(pair,build(w,int(s),int(k)))
    n+=1
print(n,'words',729*n,'coefficients')
