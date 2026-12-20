from math import comb

def rows(p,word,K):
    S,m=1,0
    while S*p<=K:S*=p;m+=1
    L=2*m+1
    M=p*S
    def pure(j):
        q=p**j
        return {q:S//q} if q<=K else {}
    def add(a,b,sign=1):
        c=a.copy()
        for k,t in b.items():c[k]=(c.get(k,0)+sign*t)%M
        return {k:t for k,t in c.items() if t}
    def mul(a,b):
        c={}
        for i,u in a.items():
            for j,v in b.items():
                if i+j<=K:c[i+j]=(c.get(i+j,0)+u*v)%M
        return {k:t for k,t in c.items() if t}
    def apply_all(F,u):
        result=[{} for f in F]
        v={0:1}
        for k in range(1,K+1):
            v=mul(v,u)
            if not v:break
            for j,f in enumerate(F):
                if k in f:result[j]=add(result[j],v,f[k])
        return result
    def F(j,b):
        q=p**j
        if not b:return pure(j)
        out={}
        c=1
        for k in range(1,min(q,K)+1):
            c=c*(q-k+1)//k
            assert (S*c)%q==0
            z=(S*c//q)*pow(b,q-k,M)%M
            if z:out[k]=z
        return out
    R=[add(pure(j),F(j,1),-1) for j in range(1,L+1)]
    for b in list(word)+[None]:
        assert all(v%S==0 for v in R[0].values())
        u={k:v//S for k,v in R[0].items()}
        if b is None:
            X=apply_all([pure(j) for j in range(1,L+1)],u)
            return min(u),[min(add(add(v,w,-1),y,-1),default=K+1)
                           for v,w,y in zip(R[1:]+[R[-1]],R,X)]
        z=apply_all([F(j,b) for j in range(1,L+1)],u)
        R=[add(x,y,-1) for x,y in zip(R[1:]+[R[-1]],z)]

def certificate(p,word,K,calc=rows):
    d,E=calc(p,word,K)
    e=E[0];c=(p-1)*d
    L=len(E)
    yes=e<=K and e>d and all(a>e+j*c for j,a in enumerate(E[1:],1))
    for j in (L+1,L+2):
        yes &= p**(j//2)>=e+(j-1)*c and (p-1)*p**(j//2)>=2*c
    return d,E,yes
if __name__=='__main__':
    for p,K in [(2,64),(3,240),(5,200)]:
        for g in range(7):
            d,E,yes=certificate(p,[1,1]+[0]*g,K)
            print(p,g,d,E,yes)
            if yes:break
