"""Cycle 5 comparison. Pass a compiled fast_suffix as the only argument."""
from collections import Counter
from pathlib import Path
from runpy import run_path
import sys

root = Path(__file__).resolve().parents[3]
api = run_path(str(root / "research/chapter18/next/check.py"))
load, first = api["load"], api["first"]


def power(p,n):
    if n == 1:
        return p
    if n % 3 == 0:
        q = [0]*len(p)
        q[::3] = power(p[:(len(p)+2)//3], n//3)
        return q
    return mul(p, power(p,n-1))


def mul(p,q):
    assert len(q) == len(p) and len(p)*4 < 65536
    def encode(a):
        return int.from_bytes(b"".join(int(x).to_bytes(2,"little") for x in a),"little")
    data = (encode(p)*encode(q)).to_bytes(4*len(p),"little")
    return [int.from_bytes(data[j:j+2],"little")%3 for j in range(0,len(p)*2,2)]


def shift(p, j):
    return [0]*j+p[:len(p)-j]


def total(*terms):
    return [sum(c*z for (c,_),z in zip(terms,row))%3 for row in zip(*(q for _,q in terms))]


def window(x,d,n):
    assert len(x) >= d+n
    return x[d:d+n]


def directed(X,N,h,a):
    # X has order 18h, N has order 42h. Remove the 378h common factor.
    L=-1-a
    m1 = power(N,9)
    m2 = power(X,21)
    m3 = shift(mul(power(N,3),power(X,15)),18*h)
    m4 = shift(power(X,22),18*h)
    m5 = shift(mul(N,power(X,20)),24*h)
    old = total((1,m1),(1+L,m2),(a+1,m3),(-L,m4))
    return old, total((1,old),(-a,m5))


def earlier(p,y,i,a):
    # Divide H by p^63. Only the first 3h terms of phi can enter.
    h=len(p)//27
    den=power(p[:3*h],7)
    num=power(y[:3*h],3)
    phi=[]
    for j in range(3*h):
        phi.append(den[0]*(num[j]-sum(phi[k]*den[j-k] for k in range(j)))%3)
    phi += [0]*(24*h)
    unit=[1]+[0]*(27*h-1)
    L=-1-a
    part3=total(((1+L)*i-L,unit),(a+1,power(phi,3)))
    part4=total((-L*i,unit),(-a,phi))
    quotient=total((1,power(phi,9)),(1+L,unit),
                   (1,shift(mul(part3,power(p,3)),18*h)),
                   (1,shift(mul(part4,power(p,4)),24*h)))
    return mul(quotient,power(p,63))


def nine(binary):
    cases = [(r[1],int(r[2])//9,int(r[3])) for line in
             (root/'research/chapter18/next/expected.txt').read_text().splitlines()
             if (r:=line.split()) and r[0]=='candidate']
    print("tie h orientation a first4_at24h fifth_at24h H_at24h H_order J normalized_lc")
    jobs = {t[:i]: cap*h for t,h,s in cases for i,cap in
            [(-4,15),(-3,15),(-2,45),(len(t),135)]}
    rows = dict(load(binary,jobs))
    for t,h,s in cases:
        a = s*(1 if t[-1]=='1' else -1)
        assert int(t[-2])==(-s)%3
        A,B=rows[t[:-2]]
        assert first(A)[0]==18*h and first(B)[0]==42*h
        X=[x*s%3 for x in window(A,18*h,27*h)]
        N=[x*s%3 for x in window(B,42*h,3*h)] + [0]*(24*h)
        old,full=directed(X,N,h,a)
        p=[s*x%3 for x in rows[t[:-4]][0][6*h:15*h]]+[0]*(18*h)
        y=[s*x%3 for x in rows[t[:-3]][0][14*h:15*h]]+[0]*(26*h)
        i=s*(1 if t[-4]=='1' else -1)
        assert full==earlier(p,y,i,a)
        A,B=rows[t]
        g=[s*x%3 for x in window(A,54*h,27*h)]
        E=total((s,B[108*h:135*h]),(-1,power(g,2)))
        assert first(E)[0]==18*h
        e=E[18*h:]+[0]*(18*h)
        direct=total((1,power(g,7)),(1,power(e,3)),(1,shift(mul(power(g,5),e),18*h)))
        assert full==direct
        j,c=first(full)
        print(t,h,s,a,old[24*h],(-a*N[0])%3,full[24*h],378*h+j,216*h+j,-c*first(g)[1])


def generate(binary):
    seeds = api["candidates"]()
    # A(K) order 2h, h multiple of three.
    parents={}
    for K,(A,B) in load(binary,{K:5*h for K,h in seeds.items()}):
        h=seeds[K]
        assert first(A)[0]==2*h
        for sign in (-1,1):
            for b in (-1,1):
                N=total((sign,B[4*h:]),(-1-b,power(A[2*h:3*h+1],2)))
                if any(N[:2*h//3]):
                    continue
                for a in (-1,1):
                    f=(N[2*h//3]+(b-a)*A[2*h]*sign)%3
                    if not f:
                        continue
                    t=K+str(sign*b%3)+str(sign*a%3)
                    parents[t]=h,sign
    return parents


def search(binary):
    parents = generate(binary)
    jobs={w:15*h for t,(h,i) in parents.items() for w in (t,t+str(i%3))}
    rows=dict(load(binary,jobs))
    counts=Counter()
    print("generated P",len(parents))
    for t,(h,i) in parents.items():
        A,B=rows[t]
        assert first(A)[0]==6*h and first(B)==(12*h,i)
        S=t+str(i%3)
        Y=rows[S][0]
        assert first(Y)[0]==14*h
        p=A[6*h:15*h]+[0]*(18*h)
        y=Y[14*h:15*h]+[0]*(26*h)
        X=total((1,power(p,3)),(i,shift(power(p,4),6*h)))
        N=power(y,3)
        for a in (-1,1):
            for s in (-1,1):
                old,full=directed([s*x%3 for x in X],[s*x%3 for x in N],h,a)
                assert full == earlier([s*x%3 for x in p],[s*x%3 for x in y],s*i,a)
                j=first(full)[0] if any(full) else 27*h
                key="low" if j<24*h else "equal" if j==24*h else "intermediate" if j<26*h else "record" if j==26*h else "higher"
                counts[key]+=1
                if j>26*h:
                    print("HIGHER",S,h,s,a,j)
    print(sorted(counts.items()))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    nine(sys.argv[1])
    search(sys.argv[1])
