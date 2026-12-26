"""Why the four pairs splitting on digit 19 missed the formal filter."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'suffix4'))
from check import add,beta,formal,multiply,power,seeds,sum_terms

def step(w,A,B,p,q,d,h):
    X=add(2*d+h,(1,B),(-p,power(A,2,2*d+h)))
    N=add(4*d+h,(1,power(A,3,4*d+h)),(p,power(A,4,4*d+h)),
          (1,power(A,5,4*d+h)),(-q,power(X,2,4*d+h)))
    M=add(7*d+h,(1,power(X,3,7*d+h)),(q,power(X,4,7*d+h)))
    return w+str(p)+str(q),N,M,3*d,d+h

expected={}
for x in '12':
    for w,right in [('21011'+x+'212211221121','22'),('21022'+x+'121122112212','21')]:
        expected[w]=right
seen=set()
for stem,A,B in seeds(Path(sys.argv[1]),14):
    for w,right in expected.items():
        if not w.startswith(stem): continue
        state=stem,A,B,1944,3888
        for t in [14,16]:
            u,a,b,d,h=state
            state=step(u,a,b,int(w[t]),int(w[t+1]),d,h)
        u,a,b,d,h=state
        assert u==w and d==17496 and 4*d+h>80172
        Z=add(2*d+h,(1,b),(-beta(w),power(a,2,2*d+h)))
        assert min(Z)==9*d//4
        v=beta(w)
        p,q=1,2
        r,s=map(int,right)
        assert ((v-p)%3==0)!=((v-r)%3==0)
        assert (p-r-q*(v-p)**2+s*(v-r)**2)%3==0
        c=(q*(v-p)-s*(v-r))%3
        e=(s-q)%3
        bound=80173
        m=multiply(power(a,2,bound-min(Z)),Z,bound)
        n=power(Z,2,bound)
        diff=add(bound,(c,m),(e,n))
        assert sorted(diff)==[74358,77274,79461,80172]
        f=sum_terms(161,(1,formal(beta(stem),w[14:]+'12')),
                        (-1,formal(beta(stem),w[14:]+right)))
        assert min(4*i+9*j for i,j in f)==153
        print(w,c,e,sorted(diff.items()))
        seen.add(w)
assert seen==set(expected)
