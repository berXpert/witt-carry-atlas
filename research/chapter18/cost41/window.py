"""Collect all new products on the open lattice below three K."""
import sys
sys.path.insert(0,'../cost39')
from next import plan, Path, Counter, row
from functools import lru_cache

def build(w,s,k):
    edge,old,(x,y,h,_,tags)=plan(w,s,k)
    u=tuple(int(v)*s%3 for v in w)
    l=3-u[0]
    terms=Counter({(side,d,-b):m for side,d,b,m in old})
    const=Counter()
    # A product of two sparse entries, or one sparse and one midpoint.
    def square(A,B,a,base,start,c,d,i):
        # c times the T cross, d times the A cross
        T=[v+a*l*t for t,v in zip(A,B)]
        for j in range(start,len(A)):
            gap=3**(base-j)
            for r in range(j,len(A)):
                v=c*T[j]*T[r]+d*A[j]*A[r]
                const[2187-gap-3**(base-r)]+=s*v*(-1 if j==r else 1)
            shift=2187-gap
            if shift<1458:continue
            X,Y=c*T[j]*a*l+d*A[j],c*T[j]
            if i==2:
                p,q=u[15:17]
                v=(row(u[:15])[1][0]-p)%3
                terms[0,3,shift]+=X+p*l*Y
                terms[1,3,shift]+=Y
                terms[0,1,shift]+=X*p*l*(1+q*v)
                terms[1,1,shift]+=X*q*v
            else:
                terms[0,3 if base==8 else 1,shift]+=X
                terms[1,3 if base==8 else 1,shift]+=Y
    for i,kind,r in tags:
        A,B=row(u[:13+2*i])
        a,b=u[13+2*i:15+2*i]
        z=(B[0]-a)%3
        if kind:
            square(A,B,a,8,2,0,r*a,i)
            square(A,B,a,7,1,0,r*b*z*a,i)
        else:
            square(A,B,a,8,2,r*b,r*b*z*a,i)
            if i==1:first=A,B,a,b,z
            if i==2:
                m=r*b*((B[1]+a*l*A[1])*a*l+z*a*A[1])
                U,V,p,q,v=first
                square(U,V,p,7,1,m*q,m*q*v*p,1)
    assert const[729]%3==edge
    assert not any(m%3 for (side,d,b),m in terms.items() if side==0 and d==1 and b==0)
    # Every unknown A13[729+t] enters X[t], Y[3t] and Y[729+729+t].
    v=int(w[14])*row(tuple(map(int,w[:15])))[1][0]%3
    assert v==1
    assert ((1+v)*int(x[h+1])+int(y[h]))%3==0
    assert (v*int(y[h])+(1+v)*terms[0,3,0]+terms[1,1,0])%3==0
    return h,tuple(sorted((b,m%3) for b,m in const.items() if b>=1458 and m%3)),tuple(sorted((*key,m%3) for key,m in terms.items() if m%3))

@lru_cache(512)
def series(pair,form):
    h,constants,terms=form
    out=[0]*729
    for j,m in constants:out[j-1458]+=m
    for side,d,b,m in terms:
        for j in range(max(1458,b)+(b-max(1458,b))%d,2187,d):
            out[j-1458]+=m*pair[side][(j-b)//d]
    return bytes(x%3 for x in out)

def read(line):
    z,j,t,x,y=line.split()
    return int(z),(int(j),t),(tuple(map(int,x)),tuple(map(int,y)))
with open(sys.argv[1]) as f:
    raw={key:pair for z,key,pair in map(read,f)}
assert len(raw)==20
rows={}
with open(sys.argv[2]) as f:
    for z,key,pair in map(read,f):
        assert key not in rows.setdefault(z,{})
        rows[z][key]=pair
assert sorted(rows)==list(range(403))
assert list(map(len,rows.values()))==[20]+[16]*402
# Group only byte-identical input pairs, preserving every state's membership.
groups={}
for z,g in rows.items():
    for j,p in g.items():groups.setdefault(j,{}).setdefault(p,[]).append(z)
counts=Counter()
pending=[]
forms=Counter()
for r in Path('../cost40/pending.txt').read_text().splitlines():
    w,s,k,unpref,rec=r.split()
    key=int(w[:11].translate(str.maketrans('12','01')),2),w[11:15]
    form=build(w,int(s),int(k))
    forms[key,form,int(rec)]+=1
    direct=series(raw[key],form)
    assert direct==series(rows[0][key],form)
    if not any(direct):
        assert not int(rec)
        pending.append(r)
for (key,form,rec),n in forms.items():
    for p,zz in groups[key].items():
        used=sum(z<=rec for z in zz)
        if not used:continue
        # Use direct ghosts without leading zeros. On positive starts
        # only index 1458 is within the audited precision.
        out=series(p,form)[:1] if rec else series(raw[key],form)
        if rec:assert out[0]==1
        j=next((i for i,x in enumerate(out) if x),-1)
        counts[rec,form[0],1458+j if j>=0 else -1,out[j]]+=n*used
for k,v in sorted(counts.items()):print(*k,v)
assert sum(counts.values())==25920
assert len(pending)==64
print(*pending,sep='\n',file=sys.stderr)
