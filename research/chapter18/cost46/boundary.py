"""Group histories by their combined reading at the 2K boundary."""
from transport import *
from collections import defaultdict
import sys

def coefficients(w,s,k,d):
    u=tuple(int(c)*s%3 for c in w)
    l=3-u[0]
    x,y,h,_,tags=tied(w,s,k,d)
    def value(X,Y):
        out=0
        for i in range(h,len(x)):
            if 1458%3**(i-h):break
            j=1458//3**(i-h)
            if int(x[i]):out+=int(x[i])*X[j]
            if int(y[i]):out+=int(y[i])*Y[j]
        a,b=X[0],Y[0]
        for i in range(1,1+max(t[0] for t in tags)):
            p,q=u[13+2*i:15+2*i]
            A,B=row(u[:13+2*i])
            v=(B[0]-p)%3
            t=B[1]+p*l*A[1]
            c=b+p*l*a
            for stage,side,r in tags:
                if stage==i:
                    out+=r*(p*A[1]*a+q*v*c if side else q*(t*c+v*p*A[1]*a))
            a,b=((1+p*l)*a+q*v*c)%3,c%3
        return out%3
    return h,tags,value

def main():
    inputs=defaultdict(list)
    with open(sys.argv[1]) as f:
        for line in f:
            z,p,t,A,B=line.split()
            inputs[int(p),t].append((int(z),A,B))
    counts=Counter()
    patterns=Counter()
    cache={}
    for w,s,k,d,g in flagged():
        h,tags,value=coefficients(w,s,k,d)
        key=int(w[:11].translate(str.maketrans('12','01')),2),w[11:15]
        if key not in cache:
            a=inputs[key]
            assert [z for z,*_ in a]==list(range(403))
            cache[key]=[([int(i) for i in X],[int(i) for i in Y]) for z,X,Y in a]
        vals=tuple(value(X,Y) for X,Y in cache[key])
        assert len(set(vals[1:]))==1
        counts[d,h,vals[0],vals[1]]+=1
        patterns[w,s,k,d]=vals
    assert len(patterns)==7040
    print('prefixes',len(cache),'histories',sum(counts.values()))
    for key,n in sorted(counts.items()):print(*key,n)
    with open(sys.argv[2],'w') as dst:
        for (w,s,k,d),vals in sorted(patterns.items()):
            if not vals[1]:print(w,s,k,d,file=dst)

if __name__=='__main__':main()
