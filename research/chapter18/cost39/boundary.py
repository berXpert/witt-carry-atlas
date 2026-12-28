from pathlib import Path
from runpy import run_path
from collections import Counter,defaultdict
import sys
code=Path('../cost33/forms.py').read_text().replace('387420489','3486784401')
ns={'__name__':'forward'}
exec(code,ns)
row,routes=ns['row'],ns['routes']

def form(w,s,k):
    u=tuple(int(c)*s%3 for c in w)
    v=u[0]
    l=3-v
    stages=[]
    for i in range(1,len(u),2):
        a,b=u[i:i+2]
        v=(v-a)%3
        if i==13:wide=(1+b*v)%3==0
        if i>=15:stages.append((a,b,v))
    cut,x,y,ties=routes(tuple(stages),0,l,2,0,(),wide)
    assert cut==k and any(i==0 and kind==1 for i,kind,r in ties)
    h=6 if k==531441 else 7
    A,B=row(u[:15])
    assert (int(x[h+1])*(1+u[14]*B[0])+int(y[h]))%3==0
    tags=[]
    # Formal coefficients multiplying the row-15 midpoint readings.
    a0,b0=(1,0),(0,1)
    def add(r,t,c):return tuple((i+c*j)%3 for i,j in zip(r,t))
    corr=(0,0)
    for i,(a,b,z) in enumerate(stages,1):
        A,B=row(u[:13+2*i])
        t=(B[1]+a*l*A[1])%3
        T=add(b0,a0,a*l)
        for j,kind,r in ties:
            if i!=j:continue
            tags.append((i,kind,r))
            for scale,term in ([(b*t,T),(b*z*a*A[1],a0)] if not kind else [(a*A[1],a0),(b*z,T)]):
                corr=add(corr,term,r*scale)
        a0,b0=add(tuple((1+a*l)*v%3 for v in a0),T,b*z),T
    return x,y,h,corr,tuple(tags)

def evaluate(X,Y,data):
    x,y,h,(c,d),tags=data
    val=c*X[0]+d*Y[0]
    t=1458
    for j in range(h,20):
        if t<=486:val+=int(x[j])*X[t]
        val+=int(y[j])*Y[t]
        if t%3:break
        t//=3
    return val%3

def main():
    forms=defaultdict(Counter)
    for line in Path('../cost38/residual.txt').read_text().splitlines():
        w,s,g,d,k,flag=line.split()
        assert (g,d)==('2','0')
        key=int(w[:11].translate(str.maketrans('12','01')),2),w[11:15]
        forms[key][form(w,int(s),int(k)),int(flag)]+=1
    counts=Counter()
    with open(sys.argv[1]) as f:
        for line in f:
            z,prefix,t,A,B=line.split()
            X,Y=list(map(int,A)),list(map(int,B))
            for (data,flag),n in forms[int(prefix),t].items():
                if int(z) and not flag:continue
                counts[bool(int(z)),flag,data[2],evaluate(X,Y,data)]+=n
    print(sum(counts.values()))
    for key,v in sorted(counts.items()):print(*key,v)
if __name__=='__main__':main()
