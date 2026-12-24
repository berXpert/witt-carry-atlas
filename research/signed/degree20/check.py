"""Rank inputs are checked separately. Recompute the full discriminant twist."""
from math import prod, comb
from pathlib import Path
import sys
from subprocess import check_output

here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent / "atlas"))
from audit import solve
from symbols import divide, moment, modulus


def verify(exe, d, factors, trit):
    assert prod(factors) == d
    result = check_output([exe,str(d),"3"],text=True,
                          input=" ".join(map(str,solve()))).splitlines()
    header,p,q,r = (list(map(int,row.split())) for row in result)
    assert header == [4*d,2*prod(x-1 for x in factors),0]
    assert [len(p),len(q),len(r)] == [3,9,27]
    assert all(sum(a)==0 for a in (p,q,r))
    assert not any(t%3 for t in p)
    assert all(sum(r[j::9])==-p[j%3] for j in range(9))
    assert all(t%3==trit for t in r)
    assert all(moment(r,j)%3==0 for j in range(26))
    assert moment(r,26)%3 == trit
    signed = divide(r,2)
    assert [moment(signed,j)%3 for j in range(21)] == [0]*20+[trit]
    # Checks the full rotated upper block used by the balanced recursion.
    N = 32*d*d
    h, = [j for j in range(27) if N*pow(16,j,81)%81 in (1,80)]
    rotated = [r[(h+j-13)%27] for j in range(27)]
    assert rotated == rotated[::-1]
    top = rotated[18:]
    assert [t%3 for t in top] == [trit]*9
    m = divide(q,1)
    i = next(j for j in range(len(m)) if moment(m,j)%3)
    assert i <= 6
    print("d",d,"central",header[2],"level 1",p)
    print("level 2",q)
    print("level 3",r)
    print("rotation center",h,"top mod 3",[t%3 for t in top])
    print("plus degree and trit",20,trit,"minus",i,moment(m,i)%3)
    assert any(p) and any(m)
    assert any(r[j]!=r[j+9] for j in range(18))
    assert i == (6 if trit==1 else 4)
    assert moment(signed,2)*pow(4,-1,9)%9 == (3 if trit==1 else 0)
    return [p,q,r]


def jets(rows):
    d = 1299163
    N = 32*d*d
    h, = [i for i in range(729) if N*pow(4,i,2187)%2187 in (1,2186)]
    roots = {}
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
        if n>=10:
            m = sum(D)
            j = [(moment(p,i)-t*moment(D,i-1))*pow(4,-1,m)%m for i in (2,4,6)]
            H = h+(3 if n%2 else 1)*pow(4,-1,729)
            e = H*pow(2,-1,729)%729 + 729
            a = j[0]
            c = (j[1]-a*comb(e-1,2))%243
            s = (j[2]-a*comb(e-1,4)-c*comb(e-2,2))%81
            rr = [w for w in range(0,243,9) if (a+c*w+s*w*w)%m==0]
            assert len(rr)==1
            roots[n]=rr[0]
            print("layer, modulus, centered coefficients, root mod 243",n,m,a,c,s,rr[0])
    print("separation mod 243",(roots[11]-roots[10])%243)

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("assertions required")
    verify(sys.argv[1],1208395,[5,241679],1)
    bottom = verify(sys.argv[1],1299163,[19,101,677],2)
    if len(sys.argv)==2:
        raise SystemExit(0)
    rows = [list(map(int,row.split())) for row in Path(sys.argv[2]).read_text().splitlines()]
    assert len(rows)==11 and rows[:3]==bottom
    jets(rows)
