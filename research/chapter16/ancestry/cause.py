from pathlib import Path
from runpy import run_path
cube=run_path(str(Path(__file__).resolve().parents[1]/'ties'/'check.py'))['cube']
def minus(f):return tuple((-v)%3 for v in f)
def plus(a,b):return tuple((v+w)%3 for v,w in zip(a,b))
def ord3(a):return next((i for i,v in enumerate(a) if v%3),len(a))
def base(N):
    # -t-t^2=x
    u=[0]*N
    for i in range(1,N):
        u[i]=(-int(i==1)-sum(u[j]*u[i-j] for j in range(1,i)))%3
    return tuple(u)
def add(a,b):
    n=len(a)
    N=len(a[0])
    h=[[0]*N for i in range(n)]
    ans=[]
    for i,(f,g) in enumerate(zip(a,b)):
        div=3**i
        assert all(x%div==0 for x in h[i])
        z=tuple((x//div+y+r)%3 for x,y,r in zip(h[i],f,g))
        ans.append(z)
        for j in range(i+1,n):
            mod=3**(j-i+1)
            f,g,z=(cube(v,mod)[:N] for v in (f,g,z))
            h[j]=[x+div*(y+r-s) for x,y,r,s in zip(h[j],f,g,z)]
    return ans
def tails(n,N):
    zero=(0,)*N
    y=add([(1,)+zero[1:]]+[zero]*n,[base(N)]+[zero]*n)[1:]
    assert y[0]==(0,1)+zero[2:]
    return y,[tuple((-v if i%2==0 else v)%3 for i,v in enumerate(f)) for f in y]
def response(w,y):
    N=len(y[0])
    return add([(int(b),)+(0,)*(N-1) for b in w+'0'],y)[-1]

def trace(w,N=150):
    a,b=tails(len(w)+1,N)
    for i in range(len(w)+1):
        f,g=[response(w[:i],z[:i+1]) for z in (a,b)]
        r=ord3(plus(f,minus(g)))
        print(w[:i] or 'empty',ord3(f),ord3(g),r if r<N else '>=150')
    return ord3(f),ord3(g),r

if __name__=='__main__':
    for w in ('12221112','12222112'):
        assert trace(w)==(141,145,141)
        assert trace('0'+w)==(141,141,148)
    assert trace('12121112')==(126,126,138)
