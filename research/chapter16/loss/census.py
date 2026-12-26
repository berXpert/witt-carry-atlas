"""Thresholds of the components of the two child orders."""
from itertools import groupby, combinations
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
D=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(D/'forecast'))
from generate import build

def cover(masks, missing, budget):
    if not missing:
        return ()
    if not budget:
        return None
    # Every solution covers this outstanding pair with some column.
    first = missing & -missing
    for m,d in masks.items():
        if m & first:
            sol=cover(masks,missing & ~m,budget-1)
            if sol is not None:
                return tuple(sorted((d,)+sol))
    return None

def report(n,rows,order):
    with order.open() as f:
        a=[tuple(map(int,l.split())) for l in f]
    assert len(rows)==len(a)==3**n
    idx=sorted(range(len(rows)),key=rows.__getitem__)
    y=[(p!=q,(p>q)-(p<q),min(p,q),abs(p-q),tuple(sorted((p,q))),(p,q),d,e,i)
       for i,(d,e,p,q) in enumerate(a)]
    k=[0]*len(y[0])
    edges=[]
    for i,j in zip(idx,idx[1:]):
        v=next(t for t,(c,b) in enumerate(zip(rows[i],rows[j]),2) if b!=c)
        edges.append((v,i,j))
        for t,(c,b) in enumerate(zip(y[i],y[j])):
            if c!=b:k[t]=max(k[t],v)
    print(n,'tie sign floor gap unordered ordered d e word',*k)
    for c in sorted(set([k[0],k[1],k[4],k[5],k[-1]-1])):
        groups=[g for _,it in groupby(idx,key=lambda i:rows[i][:c-1]) if len(g:=list(it))>1]
        print('K groups words max tied mixed-sign mixed-floor mixed-gap', c,len(groups),sum(map(len,groups)),max(map(len,groups),default=0),sum(all(y[i][0] for i in g) for g in groups),*(sum(len({y[i][t] for i in g})>1 for g in groups) for t in (1,2,3)))
    if n==11:
        for c in [757,837]:
            for t in [1,4,5,8]:
                pairs=[(i,j) for _,it in groupby(idx,key=lambda i:rows[i][:c-1])
                       for i,j in combinations(it,2) if y[i][t]!=y[j][t]]
                if not pairs:continue
                print('prefix target pairs',c,t,len(pairs))
                masks={}
                for b in range(c+1,1024):
                    mask=sum(1<<l for l,(i,j) in enumerate(pairs) if rows[i][b-2]!=rows[j][b-2])
                    masks.setdefault(mask,b)
                full=(1<<len(pairs))-1
                for h in range(1,6):
                    ans=cover(masks,full,h)
                    if ans:
                        print('fewest extra degrees through 1023',ans)
                        labels=[(row[:c-1],*(row[d-2] if len(row)>d-2 else -1 for d in ans)) for row in rows]
                        print("distinct after extra",len(set(labels)))
                        assert len(set(labels))==len(set(zip(labels,[v[t] for v in y])))
                        break
                else: raise AssertionError("no cover through five")
    def w(i):return ''.join(str(i//3**j%3) for j in range(n-1,-1,-1))
    for v,i,j in edges:
        if (v==k[-1] and n>=6) or (n==11 and v==837 and y[i][4]!=y[j][4]):print(v,w(i),a[i],w(j),a[j])

if __name__=='__main__':
    with TemporaryDirectory() as tmp:
        build(D/'ancestry/scan.cpp',Path(tmp))
        for n in range(1,12):
            rows=subprocess.check_output([tmp+'/rows',str(n)]).splitlines()
            report(n,rows,Path(sys.argv[1])/f'atlas{n}')
