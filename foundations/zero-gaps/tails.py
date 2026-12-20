def run(p,word,steps,N):
    D=len(word)+steps+3
    M=p**D
    H=(M*M*(N+1)).bit_length()
    L=(1<<(H*(N+1)))-1;mask=(1<<H)-1
    def mul(x,y):
        z=x*y&L
        return sum((((z>>(H*j))&mask)%M)<<(H*j) for j in range(N+1))
    def power(x,k):
        if k==1:return x
        z=power(x,k//2)
        y=mul(z,z)
        return mul(y,x) if k%2 else y
    prev=[1+(1<<H)]
    for n,b in enumerate(list(word)+[0]*(steps+2),1):
        prev=[power(x,p) for x in prev]
        q=p**n
        a=[0]
        for j in range(1,N+1):
            z=int(j==q)-sum(p**i*((x>>(j*H))&mask) for i,x in enumerate(prev))
            assert z%q==0
            a.append(z//q%p)
        prev.append(b+sum(v<<(j*H) for j,v in enumerate(a)))
        if n>len(word):yield a
def test(p,w,m):
    d=2**sum(b>0 for b in w)
    N=(1+m*(p-1))*d
    it=run(p,w,m,N)
    v=next(it)
    out=[]
    for a in it:
        out.append(next(((k,(x-y)%p) for k,(x,y) in enumerate(zip(a,v)) if x!=y),None))
        v=a
    assert out[0][0]==(p+(len(w)==1 or w[-2]==0))*d//2
    for j in range(1,m+1):
        assert out[j][0]==(1+j*(p-1))*d,(p,w,out)
        if j>1:assert (out[j][1]+out[j-1][1])%p==0
    print(p,w,out,flush=True)
if __name__=='__main__':
    for p in (5,7,11,13):
        for w in [[1],[1,1],[2,0,3],[0,1,p-1],[1,1,1]]:
            test(p,w,4)
