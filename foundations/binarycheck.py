from collections import Counter
def witt(p,D,N):
    M=p**D
    H=(M*M*(N+1)).bit_length()
    mask=(1<<(H*(N+1)))-1
    def mul(a,b):
        z=a*b&mask
        return sum(((z>>(H*j)&((1<<H)-1))%M)<<(H*j) for j in range(N+1))
    def exp(z,m):
        if m==1:return z
        w=exp(z,m//2)
        w=mul(w,w)
        return mul(z,w) if m%2 else w
    powers=[]
    for i in range(D):
        q=p**i
        cases=max(1,q//p)
        nex=[]
        for r in range(cases):
            res=(1<<(q*H)) if q<=N else 0
            f=1
            for row in powers:
                z=row[r%f]
                res+=f*((z% (1<<H))-z)
                f*=p
            # signed coefficient bound sum < M*M
            U={}
            for h in range(1,N+1):
                res>>=H
                a=res%(1<<H)
                if a>1<<(H-1):
                    a-=1<<H
                    res+=1<<H
                assert a%q==0
                if (a//q)%p:U[h]=(a//q)%p
            nex.append(U)
        yield nex
        if i<D-1:
            packed=[sum(v<<(h*H) for h,v in u.items()) for u in nex]
            powers.append([a+z for a in (range(p) if i else [1]) for z in packed])
            powers=[[exp(z,p) for z in row] for row in powers]
if __name__=='__main__':
    for n,A in enumerate(witt(2,12,75),1):
        print(n,Counter(min(u,default=0) for u in A))
        if n<6:
            for i,u in enumerate(A):print(' ',bin(2*i+1)[2:].zfill(n-1)[::-1],list(u))
