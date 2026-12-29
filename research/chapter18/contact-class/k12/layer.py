"""Evaluate the tight nonlinear terms through twice the boundary."""
from boundary import *
from predict import advance,add
from collections import defaultdict


def jets(R,p,i):
    a,b=primitive(p)
    v=np.zeros((320,55),int)
    for poly,start in ((a,81),(b,405)):
        for j,c in enumerate(poly):
            d=3**j
            v[:,::d]+=c*R[:,i,start:start+len(range(0,55,d))].astype(int)
    v%=3
    return [(int(row[81]),int(row[405]),bytes(v[z].astype('u1'))) for z,row in enumerate(R[:,i])]


def error(p,t,k,h,l):
    A,B=slots(p)
    x=A[0]
    m=81
    history=[]
    for u,v in zip(map(int,t[::2]),map(int,t[1::2])):
        z=(B[0]-u)%3
        P=A[1:]+[h]
        Q=B[1:]+[l]
        W=[(q+u*x*a)%3 for a,q in zip(P,Q)]
        history.append((m,u,v,z,P,W))
        h,l=(h+u*x*(1+v*z)*h+v*z*l)%3,(l+u*x*h)%3
        A,B=advance(A,B,u,v)
        m*=3
    s=B[0]
    assert s and k<len(history)
    a,b={0:-x,1:s},{0:s,1:x}
    out={}
    D=27*3**k
    for i in reversed(range(len(history))):
        m,u,v,z,P,W=history[i]
        j=k-i
        assert min(a,default=100)>=j and min(b,default=100)>=j-1
        f=a.get(j,0)
        g=b.get(j-1,0)
        if f or g:
            # The last centered slot is the constant.
            for index,(p0,w0) in enumerate(zip(P,W)):
                d=0 if index==len(P)-1 else m//3**(index+1)
                r=2*D-3**max(j,0)*d
                pp=P[0]*p0*(1 if index==0 else -1)
                ww=W[0]*w0*(1 if index==0 else -1)
                add(out,r,f*(-u*v*z*pp-v*ww)-g*u*pp)
                if g:
                    add(out,2*D-3**(j-1)*d,g*v*z*w0)
            add(out,D,g*v*z*z)
        a,b=row_back(a,b,u,v,z,x)
    return out


def evaluate(R,records):
    groups=defaultdict(list)
    for w in records:
        groups[w[:9]].append(w)
    count=Counter()
    for i,p in enumerate(words(9)):
        cases=[w for w in groups[p] if any(not c for r,c in records[w])]
        if not cases:
            continue
        vals=jets(R,p,i)
        x,s,b,_,_=prepare(R,p,i)
        for w in cases:
            t=w[9:]
            g,rem=div(pull(x,t,s)[1],b)
            k=next(j for j,y in enumerate(g) if y)
            d=3**k
            for z,(r,c) in enumerate(records[w]):
                if c:
                    continue
                results=set()
                errors={}
                for h,l,v in set(vals[1:] if z else vals[:1]):
                    if (h,l) not in errors:
                        errors[h,l]=error(p,t,k,h,l)
                    out=errors[h,l].copy()
                    for a in range(27,55):
                        add(out,d*a,g[k]*v[a])
                    assert not out.get(r),w
                    y=min(out,default=54*d)
                    results.add((y,out.get(y,0)))
                count[z,len(results)]+=1
                assert len(results)==1,(w,z,results)
                records[w][z]=list(results.pop())
    for z in (0,1):
        print('layer',z,sorted(Counter(v[z][0] for v in records.values() if not v[z][1]).items()))
    print('consistent',sorted(count.items()))


if __name__=='__main__':
    R=np.fromfile(sys.argv[1],'u1').reshape(320,512,648)
    records=json.loads(Path(sys.argv[2]).read_text())
    evaluate(R,records)
    Path(sys.argv[3]).write_text(json.dumps(records))
