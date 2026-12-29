"""Forward normalized corrections and finite reachability."""
from residual import *
from layer import jets,error
from itertools import product


def start(p,h,l):
    A,B=slots(p)
    u,v=primitive(p)
    return (A[0],B[0],A[1],B[1],A[2],B[2],h,l,u[0] if u else 0,v[0],0,0,0)


def step(state,p,q):
    x,s,A,B,C,E,h,l,a,d,r,t,y=state
    z=s-p
    c=p*x
    e=q*z
    W=B+c*A
    f=c*a-d
    b=d-e*f
    return tuple(i%3 for i in (
        x,z,A+p-q*z*z,W,C+c*A+e*W,E+c*C,h+c*(1+e)*h+e*l,l+c*h,0,b,
        r-p*d*A*A-q*f*W*W+b*q*z*z,
        t+p*d*A*C+q*f*W*(E+c*C)+b*q*z*W,
        y+p*d*A*h+q*f*W*(l+c*h)+b*q*z*(l+c*h)))


def possible(initial,target):
    todo=[initial]
    seen={initial}

    while todo:
        s=todo.pop()
        for p,q in product((1,2),repeat=2):
            u=step(s,p,q)
            if not u[9]:
                if u[-3:]==target:return True
            elif u not in seen:
                seen.add(u)
                todo.append(u)
    return False


def verify(R,D):
    pending=defaultdict(list)
    for w,values in D.items():
        for z,(r,c) in enumerate(values):
            if not c:
                pending[w[:9],z].append(w[9:])
    count=Counter()
    lengths=Counter()
    for i,p in enumerate(words(9)):
        x,s,den,data,_=prepare(R,p,i)
        J=jets(R,p,i)
        for z in (0,1):
            h,l,V=J[z]
            if data[z][1]:
                count[z,'early']+=1
                continue
            initial=start(p,h,l)
            if any(V[j] for j in range(28,54) if j not in (45,51,53)):
                count[z,'gap']+=1
            else:
                target=tuple(-V[j]%3 for j in (27,45,54))
                count[z,'possible' if possible(initial,target) else 'excluded']+=1
            for t in pending[p,z]:
                g,rem=div(pull(x,t,s)[1],den)
                k=next(j for j,v in enumerate(g) if v)
                corr=error(p,t,k,h,l)
                u=initial
                for n,(a,b) in enumerate(zip(map(int,t[::2]),map(int,t[1::2])),1):
                    u=step(u,a,b)
                    if not u[9]:break
                assert not u[9] and n<=k+1
                for j,v in zip((27,45,54),u[-3:]):
                    assert corr.get(j*3**k,0)==v*g[k]%3,(p,t,j)
                lengths[z,n]+=1
    print('prefixes',sorted(count.items()))
    print('tight lengths after boundary',sorted(lengths.items()))


if __name__=='__main__':
    verify(np.fromfile(sys.argv[1],'u1').reshape(320,512,648),json.loads(Path(sys.argv[2]).read_text()))
