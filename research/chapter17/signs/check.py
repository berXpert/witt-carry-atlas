"""Third-residue proof certificates and independent endpoint comparisons."""
from itertools import product
from pathlib import Path
import sys

# Run against the files produced by the Cycle 2 localization replay.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'localization'))
from predict import extend

root = Path(sys.argv[1])


def mul(a,b):
    return [sum(a[i]*b[j-i] for i in range(j+1)) for j in range(20)]


def seed(word):
    powers=[[1,1]+[0]*18]
    for k,x in enumerate(word+'0',1):
        powers=[mul(mul(a,a),a) for a in powers]
        h=[int(x)]
        for j in range(1,20):
            v=int(j==3**k)-sum(3**i*a[j] for i,a in enumerate(powers))
            assert v%3**k==0
            h.append(v//3**k)
        powers.append(h)
    return [v%3 for v in h]


a=seed('2101')
z=[(y-x-r)%3 for x,y,r in zip(a,seed('21010'),mul(a,a))]
assert a[1:11]==[0]*7+[2,0,0] and a[11]==1 and z[1:]==[0]*17+[1,0]
print('seed A[8:11]',a[8:11],'Z[18:20]',z[18:20])

# Bivariate expansion over F3 with A and Z of weights 4 and 9.
def sum_terms(cap,*terms):
    r={}
    for factor,poly in terms:
        for (i,j),v in poly.items():
            if 4*i+9*j<=cap:
                r[i,j]=(r.get((i,j),0)+factor*v)%3
    return {k:v for k,v in r.items() if v}


def mult(a,b,cap):
    r={}
    for (i,j),v in a.items():
        for (k,l),u in b.items():
            if 4*(i+k)+9*(j+l)<=cap:
                key=i+k,j+l
                r[key]=(r.get(key,0)+v*u)%3
    return {k:v for k,v in r.items() if v}


def cube(a):
    return {(3*i,3*j):v for (i,j),v in a.items()}


def formal(beta,suffix):
    a={(1,0):1}
    b={(2,0):beta,(0,1):1}
    for i,(p,q) in enumerate(zip(map(int,suffix[::2]),map(int,suffix[1::2]))):
        d=4*3**i
        ca=(21,57,165)[i]
        cb=ca+3*d
        x=sum_terms(cb,(1,b),(-p,mult(a,a,cb)))
        a3=cube(a)
        a4=mult(a3,a,ca)
        a=sum_terms(ca,(1,a3),(p,a4),(1,mult(a4,a,ca)),(-q,mult(x,x,ca)))
        b=sum_terms(cb,(1,cube(x)),(q,mult(cube(x),x,cb)))
    return a


routes={2:('112122','211212'),1:('221211','112121')}
for b,(left,right) in routes.items():
    delta=sum_terms(164,(1,formal(b,left)),(-1,formal(b,right)))
    target={(41,0):1,(32,4):1,(0,18):1} if b==2 else {
        (41,0):1,(32,4):2,(27,6):1,(0,18):1}
    assert delta==target
    print('beta',b,'A,Z monomials',sorted(delta.items()))



# (beta,h,c,u,v,j,l), with the coefficient at 5/2 in normalized
# twelfths recovered from -h. The A coefficient at 9/2 is always 1.
initial=(1,0,0,0,0,0,0)
def step(s,p,q):
    b,h,c,u,v,j,l=s
    b=(b-p)%3
    f=p-q*b*b
    return tuple(x%3 for x in (b,h-b*f,c-q*b*b,u+f,v+q*b,
                               j+b*(f*u-q*b*h),l+b*(f*v-q*b*c)))


def state(w):
    s=initial
    for p,q in zip(w[4::2],w[5::2]):
        s=step(s,int(p),int(q))
    return s


def advance(states):
    return {step(s,p,q) for s in states for p,q in product((1,2),repeat=2)}


states={initial}
for k in range(1,11):
    states=advance(states)
    if k==7: at_seven=states.copy()
    main={s[:3] for s in states}
    companion={s[-1] for s in states if s[:3]==(1,0,2) and s[-2]==0}
    print('pairs',k,'reachable triples, full states, l values',len(main),len(states),sorted(companion))
    if k>=3:
        assert {(2,0,0),(2,0,1),(2,0,2)}<=main and companion & {0,1}
    if k>=4:
        assert 2 in companion
assert states==at_seven

def difference(x,y,K):
    return {i:(x[i]-y[i])%3 for i in range(K+1) if x[i]!=y[i]}


def sparse(s):
    return {i:int(x) for i,x in enumerate(s) if x!='0'}


def generate(prefix):
    a,b=seeds[prefix]
    d=8*3**((len(prefix)-4)//2)
    return {w:r for w,g,r in extend(prefix,a,b,d,2*d,len(prefix)+6)}


seeds={w:(sparse(a),sparse(b)) for w,a,b in
       [row.split() for name in ('s10','s12') for row in (root/name).read_text().splitlines()] if w.startswith('2101')}
small={w:bytes([0,0]+list(map(int,s))) for w,p,q,s in
       map(str.split,(root/'f14').read_text().splitlines()) if w.startswith('2101')}
for n in [14,16,18]:
    d=8*3**((n-10)//2)
    i,j,k=81*d//2,493*d//12,247*d//6
    hits={1:0,2:0}; collisions=0
    for t in product('12',repeat=n-10):
        w='2101'+''.join(t)
        b,h,c,_,_,m,l=state(w)
        if b==2:
            expected={r:y for r,y in ((i,1),(j,h),(k,c)) if y!=0}
        elif (b,h,c,m)==(1,0,2,0):
            expected={k:(1+l)%3} if l!=2 else {}
            if l==2:collisions+=1
        else:
            continue
        x,y=[w+s for s in routes[b]]
        assert state(x)[0]==0 and state(y)[0]!=0
        rows=small if n==14 else generate(w)
        assert difference(rows[x],rows[y],k)==expected
        hits[b]+=1
    print('length',n,'cutoff',k,'routes tested',hits,'collisions',collisions)

# A second finite certificate for extending the window 18 more positions.
for x in '12':
    for key,u,v,r,s in [('1121','111211','121121',1,2),
                        ('1212','221211','112121',0,1),
                        ('2121','112122','211212',1,1),
                        ('2122','122121','112212',2,0)]:
        prefix='21011'+x+key
        rows=generate(prefix)
        assert state(prefix+u)[0]==0 and state(prefix+v)[0]!=0
        expected={j:a for j,a in [(8748,r),(8892,s)] if a}
        assert difference(rows[prefix+u],rows[prefix+v],8910)==expected
        print(prefix,u,v,r,s)
