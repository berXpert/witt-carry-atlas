"""Guaranteed positive transport from general nine-unit prefixes."""
from precision import inputs,slots,words,table,np,sys,Counter
from exact import save
from parent import pull


def trim(a):
    while a and not a[-1]:
        a.pop()
    return a


def div(a,b):
    a=trim([x%3 for x in a])
    q=[0]*len(a)
    while len(a)>=len(b):
        u=a[-1]*b[-1]%3
        k=len(a)-len(b)
        q[k]=u
        for j,x in enumerate(b):
            a[j+k]=(a[j+k]-u*x)%3
        trim(a)
    return trim(q),a


def primitive(p):
    a,b=slots(p)
    b[0]=-b[0]%3
    a,b=a[::-1],trim(b[::-1])
    u,v=a,b
    while v:
        u,v=v,div(u,v)[1]
    return [(-i)%3 for i in div(b,u)[0]],div(a,u)[0]


def observe(a,b,R):
    V=np.zeros((320,27),int)
    for poly,start in ((a,81),(b,405)):
        for j,x in enumerate(poly):
            k=3**j
            n=len(range(0,27,k))
            V[:,::k]+=x*R[:,start:start+n].astype(int)
    V%=3
    first=[]
    for row in V:
        nz=np.flatnonzero(row[1:])
        i=int(nz[0])+1 if len(nz) else None
        first.append((int(row[0]),i,int(row[i]) if i else None))
    assert len(set(first[1:]))==1
    return first[:2]


def check(R):
    counts=Counter()
    for i,p in enumerate(words(9)):
        a,b=primitive(p)
        x,s=slots(p)[0][0],slots(p)[1][0]
        data=observe(a,b,R[:,i])
        for z,(constant,r,c) in enumerate(data):
            counts[z,'covered']+=int(r is not None)
            key=save(*inputs(R,p,z))
            for t,answer in table()['smallStates'][key][1].items():
                A,B=pull(x,t,s)
                g,rem=div(B,b)
                assert not rem and g
                assert np.array_equal(np.convolve(a,g)%3,trim([i%3 for i in A])) if a else not any(A)
                v=constant*sum(g)%3
                if v:
                    assert answer==[0,v]
                elif r is not None:
                    k=next(i for i,y in enumerate(g) if y)
                    assert answer==[3**k*r,c*g[k]%3]
                else:
                    counts[z,'outside']+=1
    print('primitive transport',sorted(counts.items()))


if __name__=='__main__':
    check(np.fromfile(sys.argv[1],'u1').reshape(320,512,648))
