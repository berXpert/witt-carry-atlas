"""Close the residual cases and cross-check the layer against K6."""
from boundary import *
import subprocess


def budget(w,n,k,shallow):
    a,b=slots(w[:11])
    x,s=a[0],b[0]
    m=243
    e=f=k
    steps=[]
    for p,q in zip(map(int,w[11::2]),map(int,w[12::2])):
        s=(s-p)%3
        g=min(e,f)
        cap=min(n,3*m)
        if (m<=243 if shallow else m<3*n):
            u=min(cap,g+2*m//3)
            v=min(cap,2*m+g)
        else:
            u,v=m//3,m
        steps.append((p,q,s,u,v))
        e,f=min(3*e,f if q*s else u,e if (1+q*s)%3 else u,u),min(3*g,v)
        m*=3
    A,B={0:-x,1:s},{0:s,1:x}
    bound=m//3
    for p,q,z,u,v in reversed(steps):
        bound=min(bound,u*3**min(A,default=20),v*3**min(B,default=20))
        A,B=row_back(A,B,p,q,z,x)
    return min(bound,k*3**min(A,default=20),k*3**min(B,default=20))


def finish(R,early,D,hit,ghost):
    keys=sorted({w[:11] for w,v in D.items() if not v[0][1]})
    data=''.join(f'{p} 1943 2\n' for p in keys)
    rows={}
    for p,line in zip(keys,subprocess.check_output([ghost],input=data.encode()).splitlines()):
        a,b=line.split()
        rows[p]=a[486:1458]+b[972:]
    trits=bytes.maketrans(bytes(range(3)),b'012')
    tasks=[]
    counts=Counter()
    for w,v in D.items():
        i=int(w[:9].translate(str.maketrans('12','01')),2)
        for z,(r,c) in enumerate(v):
            if early[w][z][1]:
                continue
            if not c and z==0:
                n=min(39366,2*r)
                tasks.append((w,z,n,rows[w[:11]],False,729))
            elif not c:
                n=3*r//2
                for a in sorted(set(map(bytes,R[1:,i]))):
                    tasks.append((w,z,n,a.translate(trits),True,243))
            else:
                # K6 witness at z=0 or 1. Use full nonlinear steps
                # from nine-unit inputs.
                tasks.append((w,z,r+1,R[z,i].tobytes().translate(trits),False,243))
    raw=b''.join(a+b' '+w[9 if len(a)==648 else 11:].encode()+b' '+str(-n if short else n).encode()+b'\n'
                 for w,z,n,a,short,_ in tasks)
    answers=subprocess.check_output([hit],input=raw).splitlines()
    assert len(answers)==len(tasks)
    for (w,z,n,a,short,k),line in zip(tasks,answers):
        r,c=map(int,line.split())
        assert c and r<budget(w,n,k,short),(w,z,r,c,n,k)
        old=D[w][z]
        if old[1]:
            assert [r,c]==old,(w,z,r,c,old)
        else:
            assert r>old[0]
            D[w][z]=[r,c]
        counts[z,k,short]+=1
    print('integer prefixes',len(keys),'checks',sorted(counts.items()))
    for z in range(2):
        assert all(v[z][1] and v[z][0]<39366 for v in D.values())
        print('final',z,sorted(Counter(v[z][0] for v in D.values()).items()))


if __name__=='__main__':
    rows,early,path,hit,ghost,out=sys.argv[1:]
    D=json.loads(Path(path).read_text())
    finish(np.fromfile(rows,'u1').reshape(320,512,648),json.loads(Path(early).read_text()),D,hit,ghost)
    Path(out).write_text(json.dumps(D))
