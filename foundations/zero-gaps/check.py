from ghost import witt

def test(p,h):
    # Prefix of length h plus a new digit, with x0 fixed to 1.
    N=(p+1)*2**(h-1) if p>=5 else 100
    *_,parents,children=witt(p,h+3,N)
    count=0
    for i,u in enumerate(parents):
        w=[i//p**j%p for j in range(h)]
        d=min(u)
        T={k:(children[i].get(k,0)-u.get(k,0))%p for k in set(u)|set(children[i])}
        e=min((k for k in T if T[k]), default=N+1)
        if p>=5:
            assert d==2**sum(bool(b) for b in w)
            if not w[-1]:
                assert 2*e>(p+1)*d
            elif h>1 and w[-2]:
                assert 2*e==p*d and T[e]==pow(2*w[-2],-1,p)*pow(prev[i%(p**(h-2))][d//4],2*p,p)%p
            else:
                assert 2*e==(p+1)*d and T[e]==pow(w[-1],-1,p)*pow(last[i%(p**(h-1))][d//2],p+1,p)%p
        if i==1+p and h==2:
            print('prime',p,'interior 11','d',d,'T first',(e,T.get(e)), 'orders for 0 and 1',min(children[i]),min(children[i+len(parents)]),flush=True)
        count+=1
    return count
if __name__=='__main__':
    for p,hmax in [(2,2),(3,2),(5,4),(7,4),(11,3),(13,3),(17,2),(19,2)]:
        for h in range(1,hmax+1):
            if p>=5:
                *_,prev,last=list(witt(p,h+1,2**h))
            n=test(p,h)
            print('p',p,'h',h,'prefixes',n,flush=True)
