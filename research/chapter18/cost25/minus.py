"""Compute all 23-unit row classes with both signs of g,j."""
from runpy import run_path
from collections import Counter
from itertools import product
from multiprocessing import Pool

gate=run_path('../cost22/minus.py')['gate']
step=run_path('../support/check.py')['step']

def scan(head):
    d=head[0]
    A,B=(3-d,),(d,)
    for p,q in zip(head[1::2],head[2::2]):
        A,B=step(A,B,p,q)
    counts=Counter()
    cases=[]
    def visit(A,B,w):
        if len(w)<23:
            for p,q in product((1,2),repeat=2):
                visit(*step(A,B,p,q),w+(p,q))
            return
        for g0 in (1,2):
            t=(B[0]-g0)%3
            s=t or 1
            g=g0*s%3
            u=[s*x%3 for x in A[:7]]
            v=[s*x%3 for x in B[:7]]
            for j in (-1,1):
                key=gate(u,v,g,j,-1 if t else 1)
                if key[0]!='D':
                    counts[key]+=1
                    continue
                a,b=key[1]
                if a!=2:
                    counts['D',a]+=1
                    continue
                c=(-b-v[1]-(g-1)*u[0]*u[1])*g*u[0]%3
                p,q=(s*z%3 for z in w[-2:])
                label='delayed' if g==2 else ('opposite' if q==1 else 'matching')
                counts[label,c]+=1
                if label=='matching':
                    # After deleting g,j, orient the previous input by -s.
                    X,Y=(3-w[0],),(w[0],)
                    for a0,b0 in zip(w[1:-2:2],w[2:-2:2]):
                        X,Y=step(X,Y,a0,b0)
                    assert (Y[0]-w[-2])%3==3-s
                    old=gate([(-s*x)%3 for x in X[:7]],[(-s*y)%3 for y in Y[:7]],3-p,1,-1)
                    if old[0]!="D" or old[1][0]!=2: raise ValueError(w,old)
                if (g==2 and not c) or (g==1 and q==2 and c==1):
                    cases.append((''.join(map(str,w)),s,g,u[0],p,q,c))
    visit(A,B,head)
    return counts,cases

if __name__=='__main__':
    counts=Counter()
    with Pool(4) as pool:
        for sub,cases in pool.map(scan,product((1,2),repeat=5)):
            counts.update(sub)
            for row in cases:print(*row)
    assert sum(counts.values())==2**25
    print(counts)
