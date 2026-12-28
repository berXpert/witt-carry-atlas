"""Construct arbitrary four-coordinate targets with two interpolated blocks."""
from itertools import product
from random import Random
from runpy import run_path

prev=run_path('../cost34/linear.py')
walk,undo,start,solve,pairs=(prev[k] for k in ('walk','undo','start','solve','pairs'))
Machine=run_path('../../../exploration/coverage08.py')['Machine']

def move(v,l,z,p,q):
    x,y=v
    y=(y+p*l*x)%3
    return ((1+p*l)*x+q*(z-p)*y)%3,y

def run(jet,v,w):
    l,z=jet[0][0],jet[1][0]
    for p,q in w:
        v=move(v,l,z,p,q)
        z=(z-p)%3
    return walk(jet,w),v

def back(jet,v,w):
    init=undo(jet,w)
    l=jet[0][0]
    z=jet[1][0]
    x,y=v
    for p,q in reversed(w):
        assert p==l
        x=-(x-q*z*y)%3
        y=(y-x)%3
        z=(z+p)%3
    return init,(x,y)

initial={1:(2,1),2:(1,0)}
def from_seed(l,m,w):
    jet,(x,y)=run(start(l,m),initial[l],w[:2])
    return run(jet,((x-1)%3,y),w[2:])

def ghosts():
    small=Machine(5)
    a=small.root
    for n in range(2):
        b=small.step(a)
        for c in (1,2):
            u=small.lift(b[c][0])
            v=small.lift(small.step(b[c])[0][0])
            assert (u[3]%3,(v[5]-u[5])%3)==initial[3-c]
        a=b[0]
    assert small.step(a)[0]==a
    f=Machine(45)
    zeros=f.root
    for n in range(19):
        for word in product((1,2),repeat=5):
            state=zeros
            for c in word:state=f.step(state)[c]
            A=f.lift(state[0])
            B=f.lift(f.step(state)[0][0])
            l=3-word[0]
            jet,v=from_seed(l,2,tuple(zip(word[1::2],word[2::2])))
            assert v==(A[27]%3,(B[45]-A[45])%3)
            assert jet==(tuple(A[27-i]%3 for i in (9,3,1)),
                         tuple((B[45-i]-A[45-i])%3 for i in (9,3,1)))
        if n==18:assert f.step(zeros)[0]==zeros
        zeros=f.step(zeros)[0]
    print('ghosts: 2 seed states, 608 five-unit tests')

def triple(l,a,b):
    return ((l,-a*l%3),(l,b*l%3),(l,1))

def block(l,c):
    A=triple(l,1,-1)
    B=triple(l,-1,1)
    w=()
    for i,u in enumerate(c):
        if i:w+=A
        w+=(B+A)*u+(A+B)*(2-u)
    return w

def restricted():
    for m in range(1,5):
        u=start(1,m)
        u=walk(u,((1,1),)*2)
        a={u}
        for k in range(1,16):
            b={walk(t,triple(1,p,q)) for t in a for p,q in pairs}
            if a==b:break
            a=b
        assert a==b
        print('restricted',m,k,len(a),'of',9**m)

def low(l):
    a={(start(l,4),initial[l]):0}
    jump={}
    for n in range(1,25):
        b={}
        for (jet,v),path in a.items():
            if jet not in jump:jump[jet]=[walk(jet,(p,)) for p in pairs]
            for i,(p,q) in enumerate(pairs):
                x,y=move(v,l,jet[1][0],p,q)
                b[jump[jet][i],((x-int(n==2))%3,y)]=4*path+i
        a=b
        if len(a)==9*3*9**4:break
    assert len(a)==9*3*9**4
    print('full',l,n,len(a))
    def prefix(t,v,k):
        assert k>=n
        tail=((l,1),)*(k-n)
        code=a[back((t[0][:5],t[1][:5]),v,tail)]
        return tuple(pairs[code//4**j%4] for j in reversed(range(n)))+tail
    return prefix

def adjust(l,input_state,r,target,first):
    C=triple(l,-1,-1)
    def observe(c):
        (X,Y),(x,y)=run(*input_state,block(l,c)+(C if first else ()))
        return Y[5:]+(y,) if first else X[4:]+(x,)
    base=observe([0]*r)
    cols=[]
    for i in range(r):
        value=observe([int(j==i) for j in range(r)])
        cols.append([(x-y)%3 for x,y in zip(value,base)])
    b=[(x-y)%3 for x,y in zip(target,base)]
    if cols[0][-1]:
        c=solve(cols,b)
    else:
        assert base[-1]==target[-1]==0
        c=solve([col[:-1] for col in cols[:-1]],b[:-1])+[0]
    assert observe(c)==target
    return block(l,c)

def realize(prefix,t,v,n):
    l,z=t[0][0],t[1][0]
    m=len(t[0])-1
    C=triple(l,-1,-1)
    for h in range(6):
        suffix=C*h+((l,1),)*(-z*l%3)
        (X,Y),(x,y)=back(t,v,suffix)
        if Y[1]==l and (y or not x):break
    assert Y[:2]==(0,l) and (y or not x)
    a,b=m-3,m-2
    da,db=block(l,[0]*a),block(l,[0]*b)
    need=undo((X,Y),da+C+db)
    assert need[1][:2]==(0,3-l)
    w=prefix(need,(0,int(any(v))),n-len(da+C+db+suffix))
    u=from_seed(l,m,w)
    (_,T),(_,s)=back((X,Y),(x,y),db)
    first=adjust(l,u,a,T[5:]+(s,),True)
    mid=run(*u,first+C)
    last=adjust(l,mid,b,X[4:]+(x,),False)
    word=w+first+C+last+suffix
    assert len(word)==n and from_seed(l,m,word)==(t,v)
    return str(3-l)+''.join(str(d) for pair in word for d in pair)

if __name__=='__main__':
    ghosts()
    restricted()
    for l in (1,2):
        prefix=low(l)
        rng=Random(35+l)
        for m in (4,5,10):
            for z,h in product(range(3),repeat=2):
                t=((l,)+tuple(rng.randrange(3) for _ in range(m)),
                   (z,h)+tuple(rng.randrange(3) for _ in range(m-1)))
                for v in product(range(3),repeat=2):
                    realize(prefix,t,v,30*m-45+sum(v))
            print('targets',l,m,81)
        m=42
        line=next(s for s in open('../cost32/triangular.txt') if s.startswith(str(l)+' 24 '))
        t=((l,)+(0,)*m,(0,*map(int,line.split()[2])))
        word=realize(prefix,t,(1,2),30*m-45)
        print('triangular',l,m,len(word),word)
