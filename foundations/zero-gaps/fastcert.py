"""Compute the scaled rows by modular integer ghost powers, independent of certificate.py."""
def fast_rows(p,w,K):
    S,m=1,0
    while S*p<=K:S*=p;m+=1
    L=2*m+1
    n=1+len(w)
    M=p*S
    modulus=M*p**(n+L)
    H=(modulus**2*(K+1)).bit_length()
    mask=(1<<H)-1
    low=(1<<(H*(K+1)))-1
    def mul(a,b):
        v=(a*b)&low
        return sum((((v>>(H*j))&mask)%modulus)<<(H*j) for j in range(K+1))
    def power(x,k):
        if k==1:return x
        z=power(x,k//2)
        y=mul(z,z)
        return mul(y,x) if k%2 else y
    def coeff(x,j):return (x>>(H*j))&mask
    powers=[1+(1<<H)]
    R=[]
    for i in range(1,n+L+1):
        powers=[power(z,p) for z in powers]
        q=p**i
        raw=[int(j==q)-sum(p**h*coeff(z,j) for h,z in enumerate(powers)) for j in range(1,K+1)]
        if i<=n:
            assert all(r%q==0 for r in raw)
            u=sum((r//q%p)<<(H*j) for j,r in enumerate(raw,1))
            if i<n:powers.append(w[i-1]+u)
            else:d=next(j for j in range(1,K+1) if coeff(u,j))
        if i>=n:
            assert all((S*r)%q==0 for r in raw)
            R.append([S*r//q%M for r in raw])
    E=[]
    for j in range(1,L+1):
        q=p**j
        u=power(u,p) if q<=K else 0
        E.append(next((k for k in range(1,K+1) if (R[j][k-1]-R[j-1][k-1]-S*coeff(u,k)//q)%M),K+1))
    return d,E
