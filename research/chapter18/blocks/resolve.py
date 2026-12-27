"""Backward graph comparison with automatic precision selection."""
from predict import advance,row_back
from collections import Counter
import sys,subprocess,os
from concurrent.futures import ProcessPoolExecutor

def oracle(p):
    n=3**(len(p)//2)
    cap=5*n+2*n//3-1
    A,B=[v.encode().translate(TR) for v in subprocess.check_output([DRIVER],input=f'{p} {cap} 2\n',text=True).split()]
    assert len(A)==len(B)==cap+1 and A[2*n] and not any(A[:2*n]) and not any(B[:4*n])
    return [[(i,c) for i,c in enumerate(row) if c] for row in (A[3*n:3*n+2*n//3],B[5*n:])]
TR=bytes.maketrans(b'012',b'\0\1\2')
DRIVER=os.getenv('GHOST','../ghost')

def history(w):
    x=3-int(w[0])
    P,Q=[x],[3-x]
    H=[]
    for a,b in zip(map(int,w[1::2]),map(int,w[2::2])):
        R,W=advance(P,Q,a,b)
        H.append((a,b,W[0],P,Q))
        P,Q=R,W
    return H,P,Q

def timeline(w):
    H,P,Q=history(w)
    x,s=P[0],Q[0]
    assert s
    U,V={0:3-x,1:s},{0:s,1:x}
    j=len(H)
    out={}
    low=j
    events=[]
    for i in range(j-1,1,-1):
        a,b,z,P,Q=H[i]
        for isA,row in ((True,U),(False,V)):
            if not row:continue
            k=min(row)
            e=i+k+(0 if isA else 1)
            if e>low:continue
            if e<low:low=e;events=[]
            events.append((isA,row[k],i))
        U,V=row_back(U,V,a,b,z,x)
        L=min(low,i+min(min(U,default=100),min(V,default=100)))
        out[i]=(L,U,V,events.copy() if L==low else [])
    return H,out

def evaluate(H,out,i,ab):
    e,U,V,events=out[i]
    end=2*3**(e-1)
    assert end<=3**(len(H)-1)
    vals={}
    for row,data in zip((U,V),ab):
        for k,c in row.items():
            unit=3**k
            for r,v in data:
                t=unit*r
                if t>=end:break
                vals[t]=vals.get(t,0)+v*c
    for isA,c,l in events:
        a,b,z,P,Q=H[l]
        x=P[0]
        W=[z]+[(q+a*x*p)%3 for p,q in zip(P[1:],Q[1:])]
        for h in range(1,l+(1 if isA else 2)):
            u=(1 if h==1 else -1)*P[1]*P[h] if h<=l else 0
            if isA:
                v=(1 if h==1 else -1)*W[1]*W[h]
                d=-a*b*z*u-b*v
            else: d=-a*u+b*z*W[h-1]
            t=end-3**(e-h)
            vals[t]=vals.get(t,0)+d*c
    r=min((k for k,v in vals.items() if v%3),default=end)
    return r,vals.get(r,0)%3,end

def work(job):
    p,ws=job
    i=len(p)//2
    ab=oracle(p)
    out=[]
    for w in ws:
        H,rows=timeline(w)
        r,c,end=evaluate(H,rows,i,ab)
        out.append((w,r,c,end))
    return out

def resolve(ws,limit,workers=7):
    from collections import defaultdict
    solved={}
    ws=sorted(ws)
    with ProcessPoolExecutor(workers) as pool:
        for i in range(2,limit+1):
            tasks=defaultdict(list)
            missing=[]
            for w in ws:
                if len(w)//2<=i:
                    missing.append(w);continue
                H,rows=timeline(w)
                if i>2 and rows[i][0]<=rows[i-1][0]:
                    missing.append(w);continue
                tasks[w[:2*i+1]].append(w)
            print(i,len(ws),'groups',len(tasks),'skipped',len(missing),flush=True)
            for batch in pool.map(work,tasks.items()):
                for w,r,c,end in batch:
                    if c:solved[w]=(r,c)
                    else:missing.append(w)
            ws=missing
            if not ws:break
    return solved,ws
if __name__=='__main__':
    if not __debug__:raise SystemExit('enable assertions')
    name=sys.argv[1]
    result,remain=resolve(open(name).read().split(),int(sys.argv[2]))
    with open(name+'.txt','w') as f:
        for w,(r,c) in sorted(result.items()):print(w,r,c,file=f)
    open(name+'.left','w').writelines(w+'\n' for w in remain)
    print('solved',len(result),'remain',len(remain),Counter(r for r,c in result.values()),flush=True)
