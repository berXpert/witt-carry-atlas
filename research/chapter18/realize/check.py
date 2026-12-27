"""Necessary affine conditions on first-parent jets. Python 3.9+, no packages."""
from collections import Counter, defaultdict
from pathlib import Path
from runpy import run_path

step=run_path(str(Path(__file__).resolve().parents[1]/"support/check.py"))["step"]

# An affine form is a pair of bit sets for coefficients 1 and 2.
# Bit zero is the constant term.
zero=(0,0)
def scale(k,p):
    return (zero,p,p[::-1])[k%3]
def add(*forms):
    a,b=zero
    for c,d in forms:
        l=~(a|b)
        r=~(c|d)
        a,b=(a&r)|(c&l)|(b&d),(b&r)|(d&l)|(a&c)
    return a,b
def const(x):
    return scale(x,(1,0))


def slots(L,m):
    return {m-m//3**i:x for i,x in enumerate(L)}


def square(t,m,old,new):
    assert t<m
    ans=sum(x*old.get(m+t-i,0) for i,x in old.items())
    return add(const(ans),*(scale(-x,new[t-i]) for i,x in old.items() if i<=t))


def form(word,mode):
    # mode: first level whose preceding slots are left free
    indices=iter(range(1,500))
    def fresh():
        return (1<<next(indices),0)
    digits=list(map(int,word))
    A,B=(3-digits[0],),(digits[0],)
    m=1
    for a,b in zip(digits[1::2],digits[2::2]):
        if m>=mode:
            x=A[0]
            F=slots(A,m)
            T=slots([(B[0]-a)%3]+[(u+a*x*v)%3 for v,u in zip(A[1:],B[1:])],m)
            z=T[0]
            if m==mode:
                C=[fresh() for _ in range(m)]
                D=[fresh() for _ in range(m)]
            n=min(m,30)
            y=[add(D[i],scale(-a,square(i,m,F,C))) for i in range(n)]
            c=[]
            for i in range(n):
                c.append(add(C[i//3] if i%3==0 else zero,scale(a*x,C[i]),
                             scale(-b,square(i,m,T,y))))
            if m==81:
                assert z
                e=[add(scale(x,c[i]),scale(z,y[i//3]) if i%3==0 else zero)
                   for i in range(n)]
                return e,y[:10]
            N=min(3*m,30)
            C=c+[fresh() for _ in range(N-n)]
            D=[]
            for i in range(N):
                correction=const(T.get(i-m,0)) if i<2*m else y[i-2*m]
                D.append(add(y[i//3] if i%3==0 else zero,scale(b*z,correction)))
        A,B=step(A,B,a,b)
        m*=3
    raise ValueError(word)


def reduce_form(p,basis):
    for i in sorted(basis,reverse=True):
        a,b=p
        if (a|b)>>i&1:
            p=add(p,scale(-1 if a>>i&1 else 1,basis[i]))
    return p


def eliminate(forms,n):
    basis={}
    restrictions=[]
    for j,f in enumerate(forms):
        # change the constant to the right-hand side observation
        p=reduce_form(add(f,(0,1<<(j+1))),basis)
        i=(p[0]|p[1]).bit_length()-1
        if i<=n:
            if i>=0:restrictions.append(p)
        else:
            basis[i]=scale(1 if p[0]>>i&1 else 2,p)
    return tuple(restrictions)


def equations(w,m):
    e,y=form(w,m)
    # Move variable indices above the slots for observations.
    def shift(q):
        return tuple((a&1)|((a>>1)<<41) for a in q)
    return eliminate(map(shift,e+y),40)


def rank(forms):
    basis={}
    for p in forms:
        a,b=reduce_form(p,basis)
        i=(a|b).bit_length()-1
        if i>=0:
            basis[i]=scale(1 if a>>i&1 else 2,(a,b))
    return len(basis)


if __name__=="__main__":
    if not __debug__:raise RuntimeError("enable assertions")
    path=Path(__file__).resolve().parents[1]/"orbits/census.txt"
    words=[line.split()[0] for line in path.read_text().splitlines()]
    assert len(set(words))==len(words)==1344
    for m in (81,27,9):
        dims=[]
        for w in words:
            f=equations(w,m)
            dims.append(10-rank([(a>>31,b>>31) for a,b in f]))
        print(m,sorted(Counter(dims).items()),flush=True)
