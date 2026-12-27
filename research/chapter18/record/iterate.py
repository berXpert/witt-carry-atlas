from archive import generate, load, first, total, api
from collections import Counter
import sys

def mul(p,q):
    assert len(p)==len(q) and 4*len(p)<65536
    def enc(a):
        z=bytearray(2*len(a))
        z[::2]=bytes(a)
        return int.from_bytes(z,'little')
    b=(enc(p)*enc(q)).to_bytes(4*len(p),'little')
    return [(a+c)%3 for a,c in zip(b[:2*len(p):2],b[1:2*len(p):2])]

def div(y,p):
    x=[p[0]]
    while len(x)<len(p):
        n=min(2*len(x),len(p))
        x += [0]*(n-len(x))
        z=mul(p[:n],x)
        z[0]=(z[0]-2)%3
        x=mul(x,[(-v)%3 for v in z])
    return mul(x,y)

def cube(p):
    z=[0]*len(p)
    z[::3]=p[:(len(p)+2)//3]
    return z

def directions(p,y):
    h=len(y)
    phi=div(cube(y+[0]*(2*h)),mul(mul(cube(p),cube(p)),p))
    sigma=first(phi)[1]
    q=phi[:]
    q[0]=0
    if any(q[:2*h]):
        return []
    pp=cube(p)
    v=mul(pp,p)
    w=mul(v,q)
    r=mul(p,q)
    j=[0]*(8*h+1)
    j[::9]=q[2*h:2*h+8*h//9+1]
    out=[]
    for i in (-1,1):
        row=j[:]
        for k in range(len(row)):
            if k%3==0:
                if sigma==-1:
                    row[k]+=p[k//3]
                else:
                    row[k]+=i*((1-i)*p[k//3]-r[k//3])
            if k>=6*h:
                index=k-6*h
                row[k]+=(-v[index]+w[index]) if sigma==-1 else (-(i+1)*v[index]-w[index])
        row=[t%3 for t in row]
        if any(row):
            d,c=first(row)
            out.append((sigma,i,d-8*h,c))
        else:
            out.append((sigma,i,1,0))
    return out

def step(p,y):
    h=len(y)
    p2=mul(p,p)
    Y=mul(y+[0]*(2*h),p2)
    V=mul(Y,cube(p))
    pnew=[0]*(9*h)
    pnew[::3]=p
    pnew[8*h:]=[(u+v)%3 for u,v in zip(pnew[8*h:],Y)]
    ynew=[0]*(3*h)
    ynew[::3]=y
    ynew[2*h:]=[(u-v)%3 for u,v in zip(ynew[2*h:],V)]
    return [[(-a)%3 for a in z] for z in (pnew,ynew)]

def run(binary):
    parents=generate(binary)
    jobs={w:15*h for p,(h,i) in parents.items() for w in (p,p+str(i%3))}
    rows=dict(load(binary,jobs))
    counts=Counter()
    higher=[]
    for P,(h,i) in parents.items():
        s=P+str(i%3)
        p=[v*i%3 for v in rows[P][0][6*h:9*h]]
        y=[v*i%3 for v in rows[s][0][14*h:15*h]]
        for stage in range(4):
            results=directions(p,y)
            counts[stage,'parents']+=1
            for sig,ori,d,c in results:
                if d>=0:
                    counts[stage,'record' if not d else 'higher',sig,ori]+=1
                    if d:
                        higher.append((P,h,i,stage,sig,ori))
                        if len(higher)<8:
                            print('higher',higher[-1],flush=True)
            if stage==3 or not results:
                break
            p,y=step(p,y)
    print(sorted(counts.items()))

if __name__=='__main__':
    run(sys.argv[1])


def endpoint(binary):
    print("P h q9 p3 minus_p4 q_p4 sum")
    for P,h,i in [("1211122",9,-1),("12121212111",81,1)]:
        S=P+str(i%3)
        rows=dict(load(binary,{P:15*h,S:15*h}))
        p=[x*i%3 for x in rows[P][0][6*h:9*h]]
        y=[x*i%3 for x in rows[S][0][14*h:15*h]]+[0]*(2*h)
        q=div(cube(y),mul(mul(cube(p),cube(p)),p))
        assert q[0]==2
        q[0]=0
        assert not any(q[:2*h])
        terms=[q[26*h//9],p[8*h//3],-mul(cube(p),p)[2*h]%3,q[2*h]]
        print(P,h,*terms,sum(terms)%3)


if __name__=='__main__':
    endpoint(sys.argv[1])
