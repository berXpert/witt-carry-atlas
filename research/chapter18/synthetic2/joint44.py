"""Low endpoint graphs, raw multiplicities and suffix coverage."""
from pathlib import Path
exec(Path('fibers43.py').read_text().split('zero=[')[0])
exec("def maps(m):\n"+Path("trits40.py").read_text().split("def test(m,N):\n")[1].split("    for l in units:")[0]+"    return code,trans")

for m in (1,2,3):
    N=9**m
    code,trans=maps(m)
    assert all(len(set(f))==N for f in trans.values())
    # Starting at any signed state: all four sign lifts travel together.
    for i in range(12):
        for t in set(h//4 for h in rows[4*i]):
            assert {h for a in range(4) for h in rows[4*i+a] if h//4==t}==set(range(4*t,4*t+4))
    A=[[1<<u for u in range(N)] for _ in range(12)]
    for j in range(1,101):
        B=[[0]*N for _ in range(12)]
        for i,row in enumerate(A):
            for h in set(t//4 for t in rows[4*i]):
                b=B[h]
                for v,bits in zip(trans[i//4,h//4],row):b[v]|=bits
        holes=sum(N-bin(b).count('1') for row in B for b in row)
        if not holes:
            print('width',m,'suffix',j,'previous missing projective triples',last)
            break
        last,A=holes,B
    else:raise AssertionError

def endpoint(s):
    (X,Y),_,_=s
    return code(scale(X,l),scale(Y,l))

for l in units:
    words=[s for s,w in low['initial'](seeds,l,10) if live(s)]
    cache={}
    for n in range(3,8):
        words=[t for s in words for pair in low['pairs'] if live(t:=low['advance'](s,pair,cache))]
        if n==6:base=words
    for D in (1,2,4):
        cover={(index(s),endpoint(s)) for s in base if deficit(s,6)==D}
        for n in range(6,81):
            if len(cover)==48*N:break
            last=len(cover)
            cover={(h,trans[states[i][0],states[h][0]][u]) for i,u in cover for h in rows[i]}
        assert len(cover)==48*N
        print('prefix',l,D,n,last,len(cover))
    c=Counter((deficit(s,7),index(s),endpoint(s)) for s in words)
    actual=Counter()
    front=[(s,endpoint(s)) for s in words]
    for _ in range(3):
        front=[(t,u) for s,u in front for pair in low['pairs'] if live(t:=low['advance'](s,pair,cache))]
    for s,u in front:
        (X,Y),_,_=s
        D=deficit(s,10)
        d=10-D
        actual[D,index(s),quotient(Y[d:d-5:-1],X[d:d-5:-1]),u,endpoint(s)]+=1
    predicted=Counter()
    for D,t,R,u,v in actual:
        actual_R=R
        w=states[t][0]
        mask=1<<t
        Z=0
        steps=[]
        for _ in range(3):
            # Y'/X' = x(P+R)/(P(1+e)+x+eR)
            e=int(bool(w))
            candidates=[]
            for p in units:
                z=(w+p)%3
                # (x-eR') R = (P(1+e)+x) R' - xP
                y=[(p*(1+e)*r+(R[i] if i else -p))%3 for i,r in enumerate(R[1:])]
                x=[(int(i==0)-e*r)%3 for i,r in enumerate(R[1:])]
                prev=quotient(y,x)
                if prev[1]==(1 if not z else 2):candidates.append((z,p,prev))
            assert len(candidates)==1
            z,p,R=candidates[0]
            Z+=not w
            mask=pred(mask,p)
            steps.append((z,w))
            w=z
        b=u
        for link in reversed(steps):b=trans[link][b]
        assert b==v
        predicted[D,t,actual_R,u,v]=sum(c[D,i,u] for i in range(48) if mask>>i&1)<<Z
    assert predicted==actual
    print('raw',l,len(actual),sum(actual.values()))
