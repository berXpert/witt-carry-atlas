"""One interior zero after five units. Orders through 324 and an even tie control."""
from collections import Counter
from runpy import run_path

lib=run_path('../realize/predict.py')
machine,mul,cube=(lib[k] for k in ('machine','mul','cube'))
pairs=[(4,32),(7,35),(14,15),(16,17),(28,56),(29,57),(30,58),(31,59),(46,47),(48,49)]


def val(f):
    return next((i for i,v in enumerate(f) if v),len(f))


def main():
    step,read,state=machine(324)
    seen=set()
    counts=[Counter() for _ in range(5)]
    control=Counter()
    keys=[set() for _ in range(64)]
    def visit(u,j,i,last=0):
        kids=step(u)
        if j<5:
            for a in (1,2):
                visit(kids[a],j+1,i*2+a-1)
        elif j==5:
            visit(kids[0],6,i)
        else:
            A=bytes(read(u))
            X=bytes(read(kids[0]))
            B=bytes((x-a)%3 for x,a in zip(X,A))
            d,e=val(A),val(B)
            counts[j-6][d,e]+=1
            if j==6:
                assert (d,e)==(18,54)
            if j==8:
                assert d>=72 and e==108
            if j==9:
                assert d==108 and e>=216
            if j==10:
                assert d>=216 and e==324
            if j==7:
                b=B[72]
                assert (d,e)==(36,72) and b==last and A[36]==3-b
                Y=bytes((v-x)%3 for v,x in zip(read(step(kids[0])[0]),X))
                R=bytes((y+t-a)%3 for y,t,a in zip(Y,mul(mul(A,B,325),X,325),cube(A,325)))
                E=bytes((b*t-a)%3 for t,a in zip(B,mul(A,A,325)))
                control[val(R),val(E)]+=1
                assert val(R)>=180 and val(E)>=108
                g=bytes(b*x%3 for x in X[36:72])
                g3=cube(g,36)
                h=mul(g,mul(g3,g3,36),36)
                assert h[0]==2
                keys[i+32*(len(seen)>1)].add((b,h))
            if j<10:
                for a in (1,2):
                    visit(kids[a],j+1,i,a)
    while state not in seen:
        seen.add(state)
        visit(state,0,0)
        state=step(state)[0]
    assert step(state)[0]==state
    assert len(seen)==158
    print('states',len(seen))
    for j,t in enumerate(counts,5):
        print(j,sorted(t.items()))
    print('R,E',sorted(control.items()))
    print('class counts by label',sorted(Counter(map(len,keys)).items()))
    for i,j in pairs:
        assert keys[i].isdisjoint(keys[j])
        for b in (1,2):
            L,R=({h for a,h in keys[k] if a==b} for k in (i,j))
            hits={252+val(bytes((x-y)%3 for x,y in zip(u,v))) for u in L for v in R}
            assert L and R and hits and max(hits)<288
            print(i,j,b,len(L),len(R),sorted(hits))

if __name__=='__main__':
    main()
