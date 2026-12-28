"""Verify translated representatives, projected rules and degree-two bounds."""
from pathlib import Path
from collections import Counter
from itertools import product,combinations
from runpy import run_path

root=Path(__file__).resolve().parents[1]
step=run_path(str(root/'lifts24/orbit.py'))['step']
F=range(3)
units=(1,2)


def mixed():
    lines=(root/'lifts28/expected.txt').read_text().splitlines()
    for i,line in enumerate(lines):
        if line.split()[0] in ('1110000','2110000'):
            sig,_,sparse=line.split()
            e=bytearray(162)
            for term in sparse.split(','):
                j,v=map(int,term.split('='))
                e[j-1134]=v
            yield int(sig[0]),bytes(e),[{bytes(map(int,z)) for z in row.split()[2:]}
                                        for row in lines[i+1:i+3]]


def base(s):
    z=bytearray(108)
    z[0]=s
    for i in (402,406,408,422,424,426):z[i-324]=3-s
    return bytes(z)


def offset(z,a,b,q):
    y=bytearray(z)
    for i,u in ((405,a),(414,b),(426,b),(423,q),(429,q)):
        y[i-324]=(y[i-324]+u)%3
    return bytes(y)


def rules(y):
    x=y[81]
    s=-y[82]%3
    c=-s*y[83]%3
    a=(s*x+c)%3
    t=(y[99]-c*y[90])%3
    assert a in units
    return (2*((1+a)*t**2+(1-a)*(1-(t-1)**2))%3,(t-2)**2%3)


def check_input():
    # Canonical E is even. Recover the early parent by s Y^3 = E+g^2.
    samples=list(mixed())
    assert len(samples)==2
    for s,e,pair in samples:
        z=base(s)
        assert not any(e[1::2])
        g=(486,648)
        for j in range(972,1215):
            sq=sum(i+k==j for i,k in product(g,repeat=2))
            assert ((e[j-1134] if j>=1134 else 0)+sq)%3==(
                s*z[j//3-324]%3 if j%3==0 else 0)
        assert [set(offset(z,a,b,-i*s*a)[81:] for a in units for b in F)
                for i in (0,1)]==pair
        assert [{y[18]**2%3 for y in V} for V in pair]==[{0},{1}]
        print('base',s,''.join(map(str,z[81:])))
        for c,q in product(F,repeat=2):
            # First shift canonical origin by qQ, then shear by c.
            y=z
            for h in range(17,26):
                target=offset(z,0,0,q)
                r=(target[82+h]-y[82+h])*y[82]%3
                y=step(y,324,h,r)
            assert y==target
            g=step(z,324,1,c)
            assert step(y,324,1,c)==offset(g,0,0,q)
            assert step(e,1134,1,c)[87]==2*c%3
            for a,b,k in product(units,F,F):
                assert step(offset(z,a,b,k),324,1,c)==offset(g,a,b,k+c*b)
    for s,c,d,b,x in product(units,F,F,F,F):
        z=bytearray(108)
        z[81],z[82],z[83]=(-s*c)%3,3-s,(-s*c)%3
        z[90],z[99]=x,(d+c*x)%3
        out=[]
        for i in (0,1):
            values=set()
            for a in units:
                y=offset(z,a,b,c*b-i*s*a)
                assert (y[99]-c*y[90]-d)**2%3==i
                values.add(rules(y)[int(d==2)])
            out.append(values)
        assert out==([{1},{0}] if d==1 else [{0},{1}])
    print('canonical, shear, translations and bit menu passed')


def value(v,p):
    a,b,q=p
    return sum(i*j for i,j in zip(v,(a,b,q,a*a,a*b,a*q,b*b,b*q,q*q)))%3


def quadratic():
    # Restrict to span(A,P,Q) including both translated copies.
    for s in units:
        totals=Counter()
        for c in F:
            points=[[(a,b,(d+c*b-i*s*a)%3) for a,b in product(units,F)]
                    for d,i in product(F,(0,1))]
            ok=Counter()
            for v in product(F,repeat=9):
                # Independent of b on each row. Equivalent to vanishing
                # of the three polar terms against P+cQ.
                if (v[4]+c*v[5])%3 or (2*v[6]+c*v[7])%3 or (v[7]+2*c*v[8])%3:
                    continue
                assert sum(1 for t in F if all(
                    len({value(v,p) for p in row})==1 for row in points[2*t:2*t+2])
                    and value(v,points[2*t][0])!=value(v,points[2*t+1][0]))<=1
                for d in F:
                    a,b=({value(v,p) for p in row} for row in points[2*d:2*d+2])
                    if len(a)==len(b)==1 and a!=b:
                        assert v[5] or v[8]
                        ok[d]+=1
            totals.update(ok)
            print('quadratic restrictions',s,c,*(ok[d] for d in F))
        assert min(totals.values())>0 and len(totals)==3


if __name__=='__main__':
    check_input()
    quadratic()
