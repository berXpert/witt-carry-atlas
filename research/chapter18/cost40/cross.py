"""Compare the complete short series, grouping identical reduced input rows."""
import sys
sys.path.insert(0,'../cost39')
from next import Path,plan,Counter,row

def cross(w,s,tags,j):
    u=tuple(int(v)*s%3 for v in w)
    l=3-u[0]
    add=0
    for i,kind,r in tags:
        A,B=row(u[:13+2*i])
        a,b=u[13+2*i:15+2*i]
        z=(B[0]-a)%3
        def slot(L,k):
            return L[k] if k<len(L) else 0
        t1,t2,t3=(slot(B,k)+a*l*slot(A,k) for k in (1,2,j))
        if i==1 and not kind:first=b*(t1*(slot(B,j-1)+a*l*slot(A,j-1))+z*a*A[1]*slot(A,j-1))
        if kind:add+=r*(a*A[2]*slot(A,j)+b*z*a*A[1]*slot(A,j-1))
        else:
            add+=r*b*(t2*t3+z*a*A[2]*slot(A,j))
            if i==2:add+=r*b*(t1*a*l+z*a*A[1])*first
    return s*add%3
def read(line):
    z,j,t,x,y=line.split()
    return int(z),(int(j),t),(tuple(map(int,x)),tuple(map(int,y)))
def series(pair,terms,edge):
    out=[0]*limit
    out[729]=edge
    for i,v in extra.items():out[i]=v
    for side,d,b,m in terms:
        for i in range((-b)%d,limit,d):out[i]+=m*pair[side][(b+i)//d]
    return tuple(v%3 for v in out)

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
hist=Counter()
for r in Path('../cost38/residual.txt').read_text().splitlines():
    w,s,g,d,k,f=r.split()
    key=int(w[:11].translate(str.maketrans('12','01')),2),w[11:15]
    edge,terms,data=plan(w,int(s),int(k))
    x,y,h,_,tags=data
    c={(side,d):m for side,d,b,m in terms if not b}
    z=row(tuple(map(int,w[:15])))[1][0]
    safe=int(w[14])*z%3==1 and (int(y[h])+2*c.get((0,3),0)+c.get((1,1),0))%3==0
    limit=1458 if safe else 1230
    extra={1458-3**(8-j):cross(w,int(s),tags,j) for j in range(3,9 if safe else 4)}
    assert all(side or d!=1 for side,d,b,m in terms)
    assert series(raw[key],terms,edge)==series(rows[0][key],terms,edge)
    states=set()
    for p,zz in groups[key].items():
        hit=next((i for i,a in enumerate(series(p,terms,edge)) if a),-1)
        used=[z for z in zz if not z or int(f)]
        hist[hit]+=len(used)
        if hit<0:states.update(used)
    if states:
        assert safe and extra[1215]
        print(w,s,k,int(0 in states),len(states-{0}))
        counts[int(0 in states),len(states-{0})]+=1
print(counts,file=sys.stderr)
print(sorted(hist.items()),file=sys.stderr)
assert counts=={(1,0):128,(1,402):64}
assert hist=={-1:25920,0:180480,729:64}
