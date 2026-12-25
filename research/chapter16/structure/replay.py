from itertools import product


def cube(f,mod,lim):
    size=1+(len(f)**2 * mod**3).bit_length()//8
    packed=int.from_bytes(b''.join(v.to_bytes(size,'little') for v in f),'little')
    data=(packed**3).to_bytes(size*(3*len(f)-2),'little')
    return [int.from_bytes(data[k:k+size],'little')%mod for k in range(0,min(len(data),size*lim),size)]


def constants(m,lim,scale):
    c=1
    h=[0]*lim
    for k in range(1,min(lim,3**m)):
        assert c*scale%k==0
        h[k]=-(c*scale//k)%(3*scale)
        c=c*(3**m-k)//k
    return h


def run():
    K=73
    start=45
    stop=start+81+3
    lim=2*stop+1+K
    scale=243
    assert scale*3>=lim
    words=list(product(range(3),repeat=3))
    output={w:[] for w in words}
    history={w:[] for w in words}
    seen={}
    for m in range(1,stop+1):
        h0=constants(m,lim,scale)
        for w in words:
            h=h0.copy()
            powers=[]
            for i,(x,g) in enumerate(history[w][:5],1):
                a=cube(g,3**(i+1),lim)
                powers.append((x,a))
                for k,v in enumerate(a):
                    h[k]-=v*(scale//3**i)
                if 3**m<lim:
                    h[3**m]+=x**(3**i)*(scale//3**i)
            assert all(v%scale==0 for v in h)
            a=[(v//scale)%3 for v in h]
            x=w[m-1] if m<=3 else 0
            if x:a[3**m]=x
            history[w]=[(x,a)]+powers
            if w==(0,0,0):
                zero=a
                if m>=start:
                    if m==start: stable=zero[:K+1]
                    assert zero[:K+1]==stable
            if m>=5:
                s=2*m+1
                assert a[:s]==zero[:s]
                delta=bytes((v-u)%3 for v,u in zip(a[s:s+K],zero[s:s+K]))
                if start<=m<start+4:
                    seen[m,w]=delta
                if m>=start+81:
                    assert all((a+b)%3==0 for a,b in zip(delta,seen[m-81,w]))
            output[w].append([a[3**i+2*(m-i)] for i in range(2,min(4,m-1)+1)])
        if m>=3:
            assert any(sum(output[x,b,c][-1][i] for x in range(3))%3
                       for i in range(min(m-2,3)) for b,c in product(range(3),repeat=2)),m
    print('ok')

if __name__=='__main__':run()
