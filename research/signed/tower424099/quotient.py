from math import comb
import sys
from pathlib import Path
from audit import solve
from subprocess import check_output
from symbols import divide,moment,modulus
rows=[list(map(int,s.split())) for s in Path(sys.argv[1]).read_text().splitlines()]
d=424099
N=32*d*d
h, = [i for i in range(729) if N*pow(4,i,2187)%2187 in (1,2186)]
if not __debug__ or len(rows)!=10:
    raise SystemExit("expected ten layers with assertions enabled")
direct = check_output([sys.argv[2],str(d),"3"],text=True,input=" ".join(map(str,solve())))
source = [list(map(int,s.split())) for s in direct.splitlines()]
assert source[0]==[4*d, 2*12*16*18*100, 0] and source[1:]==rows[:3]
roots=[]
for n,row in enumerate(rows,1):
    assert len(row)==3**n and sum(row)==0
    if n>2:
        assert all(sum(row[j::3**(n-1)])==-rows[n-3][j%3**(n-2)]
                   for j in range(3**(n-1)))
    p = [(-1)**(n//2+1)*x for x in row]
    for i in range(n-1,0,-2):
        p = divide(p,i)
    D = modulus(range(n,0,-2))
    t,rem = divmod(moment(p,1),sum(D))
    assert not rem
    if n in (2,3):
        k=next(i for i in range(len(p)) if moment(p,i)%3)
        assert k==(6 if n==2 else 8)
        print(n,"degree",k)
    if n>=9:
        m=sum(D)
        j = [(moment(p,i)-t*moment(D,i-1))*pow(4,-1,m)%m for i in (2,4,6)]
        H = h+(3 if n%2 else 1)*pow(4,-1,729)
        e = H*pow(2,-1,729)%729 + 729
        a = j[0]
        c = (j[1]-a*comb(e-1,2))%m
        s = (j[2]-a*comb(e-1,4)-c*comb(e-2,2))%m
        # Common conservative precisions are 243, 81, 81.
        c,s=c%81,s%81
        print(n,"centered",a,c,s)
        if n==9:
            assert a%9==0
            u=a//9
            assert (c-6*u)%9==0
            v=(c-6*u)//9
            assert (s-u-6*v)%9==0
            w=(s-u-6*v)//9
        else:
            assert a%3==0
            u=a//3
            assert (c-u)%3==0
            v=(c-u)//3
            assert (s-v)%3==0
            w=(s-v)//3
        assert u%3==0 and v%3!=0
        root,=[z for z in range(0,27,3) if (u+v*z+w*z*z)%27==0]
        print(n,"quotient",u%27,v%9,w%3,"root",root)
        roots.append(root)
assert roots==[21,12]
