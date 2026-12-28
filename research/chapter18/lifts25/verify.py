"""Verify the 48 reported parameter jets by ordinary polynomial powering."""
from pathlib import Path
from functools import lru_cache
from words import wide,mul,extend
from witness import targets


def apply(z,deg,path):
    n=len(z)
    one=bytes([1])+bytes(n-1)
    def power(a,j):
        if j==0:return one
        if j==1:return a
        sq=power(a,j//2)
        b=mul(sq,sq,n)
        return mul(b,a,n) if j%2 else b
    # Compose from the inside. Store f/t.
    v=one
    for h in reversed(range(1,min(len(path),n))):
        if not path[h]:continue
        p=bytes(h)+power(v,h+1)
        v=bytes((a+path[h]*b)%3 for a,b in zip(v,p))
    v=bytes(path[0]*c%3 for c in v)
    @lru_cache(None)
    def term(j):
        if not j:return one
        p=term(j//2)
        p=mul(p,p,n)
        return mul(p,v,n) if j%2 else p
    out=bytearray(n)
    for i,c in enumerate(z):
        if c:
            for j,b in enumerate(term(deg+i)[:n-i],i):out[j]=(out[j]+c*b)%3
    return bytes(out)


def verify(text):
    step,read,state=wide['r']['machine'](215)
    lines=iter(text.splitlines())
    for sig,m,sparse,single in targets():
        key,kind,obs=next(lines).split()
        assert (key,obs,kind)==(sig,sparse,'single' if single else 'distinct')
        pair=[]
        for _ in range(2):
            word,params,reported=next(lines).split()
            path=list(map(int,params))
            assert path[0] in (1,2) and max(path)<=2
            assert not word[:-11].strip('0') and set(word[-11:])<={'1','2'}
            row=state
            for b in word[:-4]:row=step(row)[int(b)]
            A=read(row)
            B=bytes((a-b)%3 for a,b in zip(read(step(row)[0]),A))
            a,b,c,d=map(int,word[-4:])
            U,V,_=extend(bytes(A[54:162]),B[108:],27,a,b)
            X,W,Y=extend(U,V,81,c,d)
            s=Y[0]
            E=bytes((s*u-v)%3 for u,v in zip(W,mul(X,X,324)))
            assert sig==str(s)+''.join(str(s*X[i]%3) for i in (0,162,216,234,240,242))
            assert apply(E[162:],1134,path)==m
            y=apply(Y[:108],324,path)
            assert bytes(map(int,reported))==y[81:]
            _,_,R=extend(X,W,243,3-s,3-s)
            r=apply(R[:270],972,path)
            pair.append((word,y,r))
        (u,y,r),(v,z,t)=pair
        assert (u==v)==single
        assert [i for i in range(108) if y[i]!=z[i]]==[81]
        assert [i for i in range(270) if r[i]!=t[i]]==[243]
        assert (r[243]-t[243]+y[81]-z[81])%3==0
    assert not list(lines)
    print('verified 24 child classes, 48 parameter jets and linked parents')


if __name__=='__main__':
    text=Path(__file__).with_name('expected.txt').read_text()
    verify(text[text.index('1100000 distinct'):])
