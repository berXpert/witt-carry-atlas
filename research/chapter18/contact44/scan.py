from jets import jets,read,sys
import compare as c
from collections import Counter


def canonical(k,H,R):
    d=52488+k
    n=25586-k
    c.lenlimit={c.base:n,d:100}
    pivots=[(j,c.stride(c.base+j)) for j in R if j<n]
    Q={j:v for j,v in R.items() if j<n}
    E={i:v for i,v in H.items() if i<100}
    states=[(Q,E)]
    result=[]
    m=0
    for i in range(1,100):
        end=min(n,min(j+i*v for j,v in pivots))
        # Compare settled quotient terms and the next adjustable E term.
        def prefix(Y,X):
            return tuple(sorted((j,v) for j,v in Y.items() if m<=j<end))
        group=[(prefix(Y,X),Y,X) for Y,X in states]
        low=min(u for u,Y,X in group)
        result.extend(low)
        if end==n:return (k,E[0],tuple(result))
        states=[]
        for u,Y,X in group:
            if u!=low:continue
            options=[-X.get(i,0)*d*X[0]%3] if (d+i)%3 else range(3)
            for a in options:
                states.append((c.step(Y,c.base,i,a,False),c.step(X,d,i,a,True)))
        m=end
    assert False


def main():
    D={}
    for prefix,b,X,U,Y in read(sys.argv[1]):
        a=next(i for i,v in enumerate(X) if i%3 and v)
        D.setdefault((b,X[:a+100],U[:144],Y),prefix)
    print('inputs',len(D),flush=True)
    C={};seen={};counts=Counter()
    for i,((b,X,U,Y),prefix) in enumerate(D.items()):
        for j in [1,2]:
            k,H,R=jets(X,U,Y,b,j)
            key=(k,tuple(sorted(H.items())),tuple(sorted(R.items())))
            if key not in seen:seen[key]=canonical(k,H,R)
            u=seen[key]
            prev=C.setdefault((b,u),(j,prefix))
            if prev[0]!=j:
                print('collision',k,b,j,prefix,prev,flush=True)
                return
            counts[k]+=1
        if i%500==0:print(i,len(seen),len(C),flush=True)
    print(len(seen),len(C),counts)
if __name__=='__main__':main()
