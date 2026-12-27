"""Direct prefix calculation and alternating delay comparison."""
from collections import Counter
from runpy import run_path
from subprocess import check_output
import sys
if not __debug__:
    raise RuntimeError('enable assertions')
api = run_path('../support/check.py')


def rows(w,h):
    a,b = check_output([sys.argv[1]],input=f'{w} {6*h+1} 2\n',text=True).split()
    return [int(c) for c in a[2*h:4*h+2]],[int(c) for c in b[4*h:]]


def mul(a,b,n):
    def pack(s):
        return int.from_bytes(b''.join(x.to_bytes(4,'little') for x in s),'little')
    d = ((pack(a)*pack(b))%(1<<(32*n))).to_bytes(4*n,'little')
    return [int.from_bytes(d[i:i+4],'little')%3 for i in range(0,len(d),4)]


def delay(w,h,s):
    # u through order 16h+1 from the pair at scale h
    a,b = w if isinstance(w,tuple) else rows(w,h)
    n = 4*h+2
    a2 = mul(a,a,2*h+2)
    a4 = mul(a2,a2,2*h+2)
    y = [(v+s*p)%3 for v,p in zip(b,a2)]
    y2 = mul(y,y,2*h+2)
    X,W = [0]*n,[0]*n
    for i in range((n+2)//3):
        X[3*i],W[3*i] = a[i],y[i]
    for i in range(2*h+2):
        X[2*h+i]=(X[2*h+i]-s*(a4[i]+y2[i]))%3
    # last degree needs B at 6h+1
    for i in range(2):
        X[4*h+i]=(X[4*h+i]+a[i])%3
        W[4*h+i]=(W[4*h+i]+s*y2[i])%3
    return [(v+s*p)%3 for v,p in zip(W,mul(X,X,n))]


def compatible(a,b):
    s=b[0]
    x=s*a[0]%3
    f=[0]+[(s*v+a[0]*p)%3 for p,v in zip(a[1:],b[1:])]
    if any((v-s*p+x*r)%3 for v,p,r in zip(f[1:]+[0],a,f)):
        return
    return x,[(a[0]*p+r)%3 for p,r in zip(a,f)]


def advance(u,h,g):
    out=[0]*(3*h)
    for i,v in enumerate(u):
        out[3*i]+=v
        out[2*h+i]+=v
    r=h
    for a in g[1:]:
        r//=3
        for i in range(r):
            out[3*h-r+i]+=a*u[i]
    return [v%3 for v in out]


def isolated(row,h,g,x):
    # A non-slot can never disappear. The farthest such term survives cubing.
    slots=[h//3**i for i in range(len(g))]
    if any(c and h-i not in slots for i,c in enumerate(row)):
        return []
    coeff=[row[h-d] for d in slots]
    eta=coeff[0]
    hits=[]
    for n in range(2*len(g)):
        if not any(coeff[1:]):
            hits.append(n)
        coeff=[eta]+[(r+t+eta*v)%3 for r,t,v in
                    zip(coeff[1:]+[0],[0]+coeff[1:],g)]
        g=[(r+x*v)%3 for r,v in zip(g+[0],[0]+g)]
        x=3-x
    assert len(hits)<=1
    return hits


for j in (range(3,7) if __name__=='__main__' else ()):
    h=3**j
    counts=Counter()
    for w,a,b in api['histories'](j):
        s=b[0]
        if not s:continue
        counts['ties']+=1
        t=compatible(a,b)
        if not t:continue
        x,g=t
        a1,b1=api['step'](a,b,3-s,3-s)
        y,q=compatible(a1,b1)
        assert y==3-x and q==[(r+x*v)%3 for r,v in zip(g+[0],[0]+g)]
        u=delay(w,h,s)
        assert not any(u[:3*h])
        if not u[3*h]:
            assert any(u[3*h:])
            counts['later']+=1
            continue
        counts['central']+=1
        low=u[3*h:4*h]
        v=advance(low,h,g)
        if j<=4:
            w1=w+str(3-s)*2
            assert delay(w1,3*h,3-s)[9*h:12*h]==v
        hits=isolated(low,h,g,x)
        if hits:
            print('isolated',w,hits,flush=True)
        for i,row in enumerate([low,v]):
            assert (i in hits)==(not any(row[1:]))
            if not any(row[1:]):
                assert i in hits
                counts['isolated'+str(i)]+=1
    print(j,sorted(counts.items()),flush=True)
