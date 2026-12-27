from runpy import run_path
from collections import Counter
from pathlib import Path
import sys
api=run_path(str(Path(__file__).resolve().parents[1]/"nine/check.py"))
generate,load,earlier,power,first,total=(api[k] for k in ("generate","load","earlier","power","first","total"))

def archive(binary):
    parents=generate(binary)
    jobs={w:15*h for t,(h,i) in parents.items() for w in (t[:-2],t,t+str(i%3))}
    rows=dict(load(binary,jobs))
    counts=Counter()
    for t,(h,i) in parents.items():
        A,B=rows[t]
        k=t[:-2]
        X,W=rows[k]
        b=i*(1 if t[-2]=='1' else -1)
        e=i*(1 if t[-1]=='1' else -1)
        N=total((i,W[4*h:5*h+1]),(-1-b,power(X[2*h:3*h+1],2)))
        n=str(first(N)[0]*9//h+36) if any(N) else ">45"
        Y=rows[t+str(i%3)][0]
        p=A[6*h:15*h]+[0]*(18*h)
        y=Y[14*h:15*h]+[0]*(26*h)
        for a in (-1,1):
            for s in (-1,1):
                full=earlier([s*x%3 for x in p],[s*x%3 for x in y],s*i,a)
                j=first(full)[0] if any(full) else 27*h
                if j==26*h:
                    assert not any(N) or first(N)[0]*9==h*(int(n)-36)
                    counts[b,e,n,s*i,a]+=1
                    if b==1: print(k,h,t,i,n,s*i,a,first(N))
    print(counts)
if __name__=="__main__":
    archive(sys.argv[1])
