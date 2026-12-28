from collections import Counter, defaultdict
from runpy import run_path
from itertools import product
lib=run_path('../contact35/audit.py')
machine,mul,cube,pairs=[lib[k] for k in ('machine','mul','cube','pairs')]

def val(a):
    return next((i for i,x in enumerate(a) if x),len(a))

def sub(x,y,k=1):
    return bytes((a-k*b)%3 for a,b in zip(x,y))

def scale(x,k):
    return bytes((a*k)%3 for a in x)

def census():
    step,read,state=machine(539)
    seen=set()
    while state not in seen:
        seen.add(state)
        def visit(u,j,i):
            kids=step(u)
            if j<5:
                for a in (1,2):
                    yield from visit(kids[a],j+1,2*i+a-1)
                return
            nexts=step(kids[0])
            for b in (1,2):
                u6=nexts[b]
                u7=step(u6)[3-b]
                r8=step(u7)
                for c in (1,2):
                    A=bytes(read(r8[c]))
                    u0=step(r8[c])[0]
                    X=bytes(read(u0))
                    B=sub(X,A)
                    Y=sub(read(step(u0)[0]),X)
                    R=sub(sub(Y,mul(mul(A,B,540),X,540),-1),cube(A,540))
                    assert val(A)==108 and A[108]==3-b
                    assert val(B)==216 and B[216]==3-b
                    E=sub(scale(B,3-b),mul(A,A,540))
                    yield len(seen)-1,i,b,c,scale(X[108:216],3-b),E,scale(R,3-b)
        yield from visit(state,0,0)
        state=step(state)[0]
    assert state==step(state)[0]
    print('states',len(seen))

def graph(g,E,R):
    e=E[252:324]
    g3=cube(g,108)
    g5=mul(g3,mul(g,g,108),108)
    h=sub(mul(g5,mul(g,g,108),108),cube(e,108),-1)
    h=h[:36]+sub(h[36:],mul(g5,e,72),-1)
    # R^3/g^6 after stripping degree 810 only sees the constant of g^6.
    assert g[0]==1 and not any(g[1:18])
    guess=h[:54]+sub(h[54:],mul(g3,R[486:],54))
    full=guess[:54]+sub(guess[54:],cube(R[486:],54))
    return h,guess,full

def main():
    total=Counter()
    points=defaultdict(set)
    for z,i,b,c,g,E,R in census():
        assert val(E)>=252 and val(R)>=486
        h,guess,f=graph(g,E,R)
        assert val(R)==486 and val(sub(h,f))==val(sub(guess,f))==54
        w=36 if b==c else 0
        assert val(h)==val(guess)==val(f)==w and h[w]==1
        total[b,c,val(E),val(R),756+val(h),756+val(f)]+=1
        points[i+32*bool(z),b,c].add(h)
    for k,v in sorted(total.items()):print(*k,v)
    for i,j in pairs:
        for b,c in product((1,2),repeat=2):
            x,y=points[i,b,c],points[j,b,c]
            cuts={756+val(sub(u,v)) for u in x for v in y}
            assert len(cuts)==1 and max(cuts)<810
            print(i,j,b,c,len(x),len(y),*cuts)
if __name__=='__main__':
    main()
