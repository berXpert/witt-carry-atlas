"""Single-seed graph tests by the centered projection and delayed response."""
from collections import Counter
from fractions import Fraction
from subprocess import check_output, run
from tempfile import TemporaryDirectory
import sys
sys.path.insert(0,'../blocks')
from predict import slots,advance,quiet,row_back,add
from short_ghost import ghost

if not __debug__:
    raise RuntimeError('enable assertions')
S='112112121222'
seeds=['122211211','211112122']


def test(seed,t):
    sign=1 if seed==seeds[0] else 2
    A,B=slots(seed)
    A,B=([sign*v%3 for v in row] for row in (A,B))
    x=A[0]
    assert (x,B[0])==(2,1)
    hist=[]
    m=81
    tail=t+S
    for a,b in zip(map(int,tail[::2]),map(int,tail[1::2])):
        hist.append((A,B,m,a,b))
        A,B=advance(A,B,a,b)
        m*=3
    assert quiet(A,B)
    s=B[0]
    U,V={0:-x,1:s},{0:s,1:x}
    steps=[]
    for A,B,m,a,b in hist[::-1]:
        z=(B[0]-a)%3
        steps.append((A,B,m,a,b,z,U,V))
        U,V=row_back(U,V,a,b,z,x)
    d=min(set(U)|set(V))
    limit=54*3**d
    out={}
    for row,data in zip((U,V),jets[seed]):
        for k,c in row.items():
            for i,v in enumerate(data):
                if i*3**k>limit:break
                add(out,i*3**k,sign*c*v)
    for A,B,m,a,b,z,U,V in steps:
        P=A[1:]
        W=[(q+a*x*p)%3 for p,q in zip(P,B[1:])]
        def sq(r):return [r[0]**2]+[-r[0]*u for u in r[1:]]+[0]
        for j,(p,w,l) in enumerate(zip(sq(P),sq(W),[z]+W)):
            r=2*m-m//3**j
            for k,c in U.items():
                assert m*3**k>=81*3**d
                if 3**k*r//3<=limit:add(out,3**k*r//3,c*(-a*b*z*p-b*w))
            for k,c in V.items():
                assert 3*m*3**k>=81*3**d
                if 3**k*r<=limit:add(out,3**k*r,c*(-a*p+b*z*l))
    target=51*81*3**(len(t)//2)
    if not out:
        assert seed==seeds[1]
        # First departure from the alternating extension.
        i=next(i for i in range(len(t)//2) if t[2*i:2*i+2]!=('22','11')[i%2])
        a,b=(2,1) if i%2==0 else (1,2)
        assert t[2*i:2*i+2]==str(a)+str(b)
        _,_,h,_,_,z,U,V=steps[-i-1]
        assert h==81*3**i and z==a
        j=min(set(U)|set(V))
        assert V.get(j) and U.get(j)==z*x*V[j]%3
        assert i+j==d
        # Until h+1 only the delayed discrepancy and the leading square enter.
        for l in range(j,j+i+5):
            assert (U.get(l,0)-z*x*V.get(l,0))%3==0
        A,B=advance(steps[-i-1][0],steps[-i-1][1],a,b)
        lead=V[j]*z*A[1]**2
        for C,D,m,c,f,y,R,Q in steps[:-i-1]:
            p=C[1]
            w=(D[1]+c*x*p)%3
            for l,v in R.items():
                assert m*3**l>=3*h*3**j
                if m*3**l==3*h*3**j:lead+=v*(-c*f*y*p*p-f*w*w)
            for l,v in Q.items():
                assert m*3**l>=h*3**j
                if m*3**l==h*3**j:lead+=v*(-c*p*p+f*y*y)
        assert h*3**j<target
        if lead%3:return "boundary",Fraction(h*3**j,target)
        bound=(h+1)*3**j
        assert limit<bound<target
        return 'delay',Fraction(bound,target)
    r=min(out)
    return ('early' if r<target else 'match' if r==target else 'gain'),Fraction(r,target)


jets={}
for w in seeds:
    A,B=ghost(w,459)
    jets[w]=A[243:298],B[405:460]
    assert A[243]==B[405]==0
assert slots(seeds[0])==tuple([[2*v%3 for v in a] for a in slots(seeds[1])])
with TemporaryDirectory() as tmp:
    exe=tmp+'/aligned'
    run(['c++','-std=c++17','-O3','../blocks/aligned.cpp','-o',exe],check=True)
    for k in range(1,11):
        raw=check_output([exe,str(k)],input=seeds[0]+S+'\n',text=True)
        words=[line.split()[1] for line in raw.splitlines() if line.split()[2]=='12']
        for w in seeds:
            counts=Counter()
            for t in words:
                key=test(w,t)
                counts[key]+=1
                power=t=='2211'*(k//2)
                assert key[0]=='match' if power else key[0] in ('early','delay','boundary')
            assert sum(n for (label,r),n in counts.items() if label=='match')==int(k%2==0)
            print(k,w,len(words),max((r for (label,r) in counts if label!='match'),default='-'))
            for (label,r),n in sorted(counts.items()):
                print(' ',label,r,n)
