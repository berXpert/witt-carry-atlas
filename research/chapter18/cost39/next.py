"""Evaluate the short post-boundary series on its common dilation lattice."""
from boundary import form,row,evaluate,Path,Counter,defaultdict,sys
from functools import lru_cache

def plan(w,s,k):
    x,y,h,c,tags=data=form(w,s,k)
    assert tuple(t[:2] for t in tags)==(((1,0),) if h==6 else ((1,0),(1,1),(2,0)))
    u=tuple(int(v)*s%3 for v in w)
    l=3-u[0]
    terms=Counter()
    edge=0
    for j in range(h,20):
        for side,poly in enumerate([x,y]):
            if int(poly[j]):terms[side,3**(j-h+1),4374]+=int(poly[j])
    for i,kind,r in tags:
        A,B=row(u[:13+2*i])
        a,b=u[13+2*i:15+2*i]
        z=(B[0]-a)%3
        t=B[1]+a*l*A[1]
        den=3**(2-i-kind)
        t2=B[2]+a*l*A[2]
        if i==1 and not kind:first=-b*(t*t+z*a*A[1]**2)
        if kind:edge+=r*(-a*A[2]**2-b*z*a*A[1]**2)
        else:
            edge-=r*b*(t2**2+z*a*A[2]**2)
            if i==2:edge+=r*b*(t*a*l+z*a*A[1])*first
        # Multipliers of the adjusted second and first midpoint arrays.
        def send(side,j,val):
            if i==1:
                terms[side,j,0]+=val
            else:
                p,q=u[15:17]
                v=(row(u[:15])[1][0]-p)%3
                if side==0:
                    terms[0,3*j,0]+=val
                    terms[0,j,0]+=val*p*l*(1+q*v)
                    terms[1,j,0]+=val*q*v
                else:
                    terms[0,3*j,0]+=val*p*l
                    terms[1,3*j,0]+=val
        m=r*b*(z if kind else t)
        send(1,den,m)
        send(0,den,m*a*l)
        send(0,den*(3 if kind else 1),r*a*A[1]*(1 if kind else b*z))
    return edge*s%3,tuple(sorted((*key,m%3) for key,m in terms.items() if m%3)),data

@lru_cache(4096)
def hit(pair,terms,edge):
    assert not any(side==0 and d==1 for side,d,b,m in terms)
    for delta in range(990):
        v=sum(m*pair[side][(delta+b)//d] for side,d,b,m in terms if (delta+b)%d==0)%3
        if delta==729:v=(v+edge)%3
        if v:return delta,v
    return -1,0

def main():
    keys=defaultdict(Counter)
    for line in Path('../cost38/residual.txt').read_text().splitlines():
        w,s,g,d,k,flag=line.split()
        key=int(w[:11].translate(str.maketrans('12','01')),2),w[11:15]
        keys[key][plan(w,int(s),int(k)),int(flag)]+=1
    hist=Counter()
    with open(sys.argv[1]) as f:
        for line in f:
            z,prefix,t,A,B=line.split()
            pair=tuple(map(int,A)),tuple(map(int,B))
            for ((edge,terms,data),flag),n in keys[int(prefix),t].items():
                if int(z) and not flag:continue
                delta,v=hit(pair,terms,edge)
                assert evaluate(*pair,data)==(v if delta==0 else 0)
                hist[bool(int(z)),flag,data[2],delta,v]+=n
    assert sum(hist.values())==206464
    for key,v in sorted(hist.items()):print(*key,v)
if __name__=='__main__':main()
