"""Read each witness forward with the original inhomogeneous recurrence."""
from pathlib import Path
import sys

def index(w):
    assert w[0]=='1' and len(w)%2==0
    b=int(w[1])
    m=(1-b)%3
    e=[0]*len(w)
    v=e.copy()
    for i in range(2,len(w),2):
        h,c=map(int,w[i:i+2])
        delta=[(h*m*r-b*s)%3 for r,s in zip(e,v)]
        delta[0]=(delta[0]+b-h*m*m)%3
        delta[1]=(delta[1]+h*m)%3
        v=[(r+s)%3 for r,s in zip(v,[0,0]+delta)]
        e=[(r-c*s)%3 for r,s in zip(e,v)]
        m=(m-c)%3
        b=c
    assert m==0
    z=next(i for i,x in enumerate(e) if x)
    return z//2,1+z%2

best={}
for line in Path(__file__).with_name('centers.txt').read_text().splitlines():
    j,f,n,w=line.split()
    key=int(j),int(f)
    assert key==index(w) and len(w)==int(n) and key not in best
    best[key]=int(n)
old={index(w):len(w) for _,_,w in (l.split() for l in sys.stdin.read().splitlines()[1:])}
assert old=={k:n for k,n in best.items() if n<=32}
print(len(best),'verified,',len(old),'previous minima matched')
