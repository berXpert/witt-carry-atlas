"""Group unresolved suffixes by their last necessary nonlinear step."""
import sys
sys.path[:0]=['k12']
from boundary import *
import subprocess
from collections import defaultdict


def plan(w,n,k):
    start=13 if k==2187 else 11
    a,b=slots(w[:start])
    x,s=a[0],b[0]
    m=729 if start==13 else 243
    e=f=k
    steps=[]
    for p,q in zip(map(int,w[start::2]),map(int,w[start+1::2])):
        s=(s-p)%3
        g=min(e,f)
        cap=min(n,3*m)
        u=min(cap,g+2*m//3)
        v=min(cap,2*m+g)
        steps.append((p,q,s,m,u,v))
        e,f=min(3*e,f if q*s else u,e if (1+q*s)%3 else u,u),min(3*g,v)
        m*=3
    assert s and m==1594323
    A,B={0:-x,1:s},{0:s,1:x}
    bound=m//3
    last=243 if start==13 else 81
    for p,q,z,m,u,v in reversed(steps):
        h=3**min(A,default=20)
        l=3**min(B,default=20)
        if min(h*m//3,l*m)<n:
            last=max(last,m)
        if m<=last:
            bound=min(bound,u*h,v*l)
        A,B=row_back(A,B,p,q,z,x)
    return min(bound,k*3**min(A,default=20),k*3**min(B,default=20)),last


def inputs11(keys,ghost,m=243):
    data=''.join(f'{p} {8*m-1} 2\n' for p in keys)
    rows={}
    for p,line in zip(keys,subprocess.check_output([ghost],input=data.encode()).splitlines()):
        a,b=line.split()
        rows[p]=a[2*m:6*m]+b[4*m:]
    return rows


def close(R,D,exe,ghost):
    keys=sorted({w[:11] for w,v in D.items() if not v[0][1]})
    rows=inputs11(keys,ghost)
    trits=bytes.maketrans(bytes(range(3)),b'012')
    deep={}
    for scale in (0,1,2):
        tasks=[]
        for w,v in D.items():
            i=int(w[:9].translate(str.maketrans('12','01')),2)
            for z,(r,c) in enumerate(v):
                if c:
                    continue
                n=min(118098,[3*r//2,r+1,2*r][scale])
                limit,last=plan(w,n,243 if z else 729)
                if z:
                    sources=sorted(set(map(bytes,R[1:,i])))
                    for a in sources:
                        tasks.append((w,z,n,a.translate(trits),last,limit))
                else:
                    if limit<n:
                        p=w[:13]
                        if p not in deep:
                            deep.update(inputs11([p],ghost,729))
                        limit,last=plan(w,n,2187)
                        tasks.append((w,z,n,deep[p],last,limit))
                    else:
                        tasks.append((w,z,n,rows[w[:11]],last,limit))
        if not tasks:break
        print('pass',scale,sorted(Counter((z,last) for _,z,_,_,last,_ in tasks).items()),flush=True)
        raw=b''.join(a+b' '+w[{648:9,1944:11,5832:13}[len(a)]:].encode()+f' {n} {last}\n'.encode()
                     for w,z,n,a,last,limit in tasks)
        ans=subprocess.check_output([exe],input=raw).splitlines()
        assert len(ans)==len(tasks)
        results=defaultdict(set)
        for (w,z,n,a,last,limit),line in zip(tasks,ans):
            r,c=map(int,line.split())
            assert (r<limit if c else n<=limit),(w,z,n,last,limit,r,c)
            results[w,z].add((r,c))
        for (w,z),v in results.items():
            assert len(v)==1,(w,z,v)
            r,c=v.pop()
            assert r>=D[w][z][0]+(scale==0)
            D[w][z]=[r,c]

        print('remaining',sorted(Counter((z,r) for v in D.values() for z,(r,c) in enumerate(v) if not c).items()),flush=True)
    assert all(c and r<118098 for v in D.values() for r,c in v)
    print('eleven-unit prefixes',len(keys),'thirteen-unit prefixes',len(deep))
    for z in range(2):
        print('final',z,sorted(Counter(v[z][0] for v in D.values()).items()))


if __name__=='__main__':
    rows,path,exe,ghost,out=sys.argv[1:]
    D=json.loads(Path(path).read_text())
    close(np.fromfile(rows,'u1').reshape(320,512,648),D,exe,ghost)
    Path(out).write_text(json.dumps(D))
