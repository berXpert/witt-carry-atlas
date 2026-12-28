from runpy import run_path
from collections import Counter
from pathlib import Path
step=run_path('../support/check.py')['step']
# Retain every available slot in the inherited linear recurrence.
src=Path('../cost22/minus.py').read_text()
exec(src[src.index('def gate'):src.index('def failures')].replace('range(2)','range(len(J)-1)'))
def descend(w,s,g):
    d=[s*int(x)%3 for x in w]
    A,B=(3-d[0],),(d[0],)
    rows=[]
    for p,q in zip(d[1::2],d[2::2]):
        rows.append((A,B,p,q))
        A,B=step(A,B,p,q)
    key,D=gate(A,B,g,1,-1)
    assert key=='D' and D[0]==2
    l=A[0]
    C=[0]+[g*l*(-D[i]-B[i]-(g-1)*l*A[i])%3 for i in range(1,9)]
    if g==2:
        slot=next((i for i,x in enumerate(C) if x),0)
        return slot,[]
    if d[-1]==1:return 1,"opposite"
    X,Y,p,q=rows[-1]
    old=gate([(-x)%3 for x in X],[(-x)%3 for x in Y],3-p,1,-1)
    assert old[0]=="D" and old[1][0]==2
    E=1
    path=[]
    while len(C)>1:
        P,Q,p,q=rows.pop()
        l=P[0]
        w0=(Q[0]-p)%3
        c=C[1]
        a=(c*(1+q*w0)+q*E*w0)%3
        b=q*(c*w0+E*w0)%3
        path.append((p,q,w0,l,c,E,b))
        # Terms multiplying a vanish at each continuing step.
        C=[p*l*a%3]+[p*l*(x*(1+q*w0)+c*(-l*P[i]+q*(Q[i]+p*l*P[i])))%3 for i,x in enumerate(C[2:],1)]
        E=b
        if C[0]:return len(path),path
    return 0,path

import sys
from hashlib import sha256
rows=Path(sys.argv[1]).read_bytes()
print(sha256(rows).hexdigest())
counts=Counter()
for line in rows.decode().splitlines():
    if line.startswith("delay"):
        print(line)
        break
    w,s,g=line.split()
    n,path=descend(w,int(s),int(g))
    label="delayed" if g=="2" else ("opposite" if path=="opposite" else "matching")
    counts[label,n]+=1
    if not n and g=="1":
        assert path[0][:3]==(1,2,2) and path[1][2]==0
    if not n:print(w,s,g)
print(counts)

old=Counter()
for line in Path('../cost26/descend.txt').read_text().splitlines()[1:-2]:
    w,s,g=line.split()
    s=int(s)
    extension=w+str(s*int(g)%3)+str(s)
    n,path=descend(extension,3-s,1)
    assert n==1 and path!='opposite'
    old[g,n]+=1
print('previous',old)
