from itertools import product
def power(f,mod,lim):
    packed=int.from_bytes(b''.join(v.to_bytes(4,'little') for v in f),'little')
    data=(packed**2).to_bytes(4*(2*len(f)-1),'little')
    return [int.from_bytes(data[i:i+4],'little')%mod for i in range(0,min(len(data),4*lim),4)]
def run():
    K=28
    start=36
    stop=start+32+4
    lim=stop+1+K
    scale=64
    words=list(product(range(2),repeat=4))
    history={w:[] for w in words}
    seen={}
    for m in range(1,stop+1):
        c=1
        h0=[0]*lim
        for j in range(1,min(lim,2**m)):
            assert c*scale%j==0
            h0[j]=-(c*scale//j)%(2*scale)
            c=c*(2**m-j)//j
        arows={}
        for w in words:
            h=h0.copy()
            powers=[]
            for i,g in enumerate(history[w][:6],1):
                y=power(g,2**(i+1),lim)
                powers.append(y)
                for k,v in enumerate(y):
                    h[k]-=v*(scale//2**i)
            if 2**m<lim:h[2**m]=0
            assert all(v%scale==0 for v in h)
            a=[(v//scale)%2 for v in h]
            if m<=4:a[2**m]=w[m-1]
            history[w]=[a]+powers
            if not any(w):
                zero=a
                if m>=start:
                    if m==start: stable=zero[:K+1]
                    assert zero[:K+1]==stable
            if m>=start:
                s=m+1
                assert a[:s]==zero[:s]
                delta=bytes((v-u)%2 for v,u in zip(a[s:s+K],zero[s:s+K]))
                if m<start+5:seen[m,w]=delta
                if m>=start+32:assert delta==seen[m-32,w]
            arows[w]=a
        if m>=4:
            witnesses=[(i,u,v) for i in range(3,min(m,6)) for u,v in product(range(2),repeat=2)
                if sum(arows[x,y,u,v][2**i+(m-i)] for x,y in product(range(2),repeat=2))%2]
            assert bool(witnesses)==(m!=4)
run()
