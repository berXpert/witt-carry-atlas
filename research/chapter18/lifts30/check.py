"""Width-81 mixed fibers. Verify the two quartics and the cubic obstruction."""
from itertools import combinations, product
from pathlib import Path
from runpy import run_path

root=Path(__file__).resolve().parents[1]
old=run_path(str(root/'lifts29/check.py'))
step=old['step']
F=range(3)


def readings(y):
    x,r,z,w,p,q=(y[i-324] for i in (405,406,407,408,414,423))
    # c=r*z, c^2=z^2. Use linear signed shears in a*t^2 and a*t.
    t=q-r*z*p
    at2=(x-z)*(-r*q*q-z*p*q+(r-w)*p*p)
    at=(x-z)*(-r*q+z*p)
    return (t+at2-at)%3,(q*q+r*z*p*q+z*z*p*p-t+1)%3


def selector(E,e,y):
    """Check centering via the child: normalize E while tracking elementary maps."""
    # Obtain d by pulling Z forward through the inverse normalizing maps.
    e=e[:136]+bytes(26)
    c=2*e[87]%3
    undo=[]
    for h in range(1,18):
        if h==2:continue
        i=1218+3*h-1134
        b=2*(E[i]-e[i])%3
        e=step(e,1134,h,b)
        if b:undo.append((h,b))
    assert e[:136]==E[:136]
    # Each nontrivial step has 3-power order on these jets. Repeated
    # application until it cycles yields the inverse on this vector.
    for h,b in reversed(undo):
        current=y
        while True:
            v=step(current,324,h,b)
            if v==y:break
            current=v
        y=current
    return c,(y[99]-c*y[90])%3


def check_families():
    n=0
    for s,E,orbits in old['mixed']():
        Z=old['base'](s)
        for c in F:
            family=set()
            for h in (0,1,2):
                def move(v,start):
                    return step(step(v,start,17,h),start,1,c)
                e=move(E,1134)
                w=move(Z,324)
                k,d=selector(E,e,Z)
                assert k==c and d==(w[99]-c*w[90])%3
                family.add(d)
                for label,orbit in enumerate(orbits):
                    for tail in orbit:
                        y=move(Z[:81]+tail,324)
                        assert y[:81]==Z[:81]
                        assert y[82:85]==bytes(j%3 for j in (-s,-s*c,-s*(1+c*c)))
                        assert readings(y)[int(d==2)]==label^(d==1)
                        n+=1
            assert family==set(F)
    print('transported actual points',n)
    n=0
    for s,c,d,u,p,label in product((1,2),F,F,(1,2),F,(0,1)):
        y=bytearray(100)
        a=s*u%3
        t=(d-label*a)%3
        y[81:85]=bytes(v%3 for v in (u-s*c,-s,-s*c,-s*(1+c*c)))
        y[90]=p
        y[99]=(t+c*p)%3
        assert readings(y)==((t+a*(t*t-t))%3,(t-2)**2%3)
        assert readings(y)[int(d==2)]==label^(d==1)
        n+=1
    print('projected points',n)


def check_quadratics():
    # Verify the possible nonzero odd-in-a coefficients of a cubic.
    for i,j in combinations(F,2):
        options=[]
        for v in product(F,repeat=6):
            if not any(v):continue
            if all(sum(b*m for b,m in zip(v,(1,p,t,p*p,p*t,t*t)))%3==0
                   for p,t in product(F,(i,j))):
                options.append(v)
        assert set(options)=={tuple(l*b%3 for b in (i*j,0,-i-j,0,0,1)) for l in (1,2)}
        print('translations',i,j,'nonzero possibilities',len(options))
    assert len({(l*c*c%3,l*c%3,l) for l in (1,2) for c in F})==6


if __name__=='__main__':
    check_families()
    check_quadratics()
