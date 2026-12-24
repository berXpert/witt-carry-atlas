"""Predict W² using the finite character trace, excluding the trivial character."""
from fractions import Fraction as F
from itertools import accumulate
from ast import literal_eval
from pathlib import Path
import sys
import subprocess
import tempfile

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / 'atlas'))
from audit import solve,kernel


def val(z):
    if not z:
        return 1000
    def v(x):
        n = 0
        while x % 3 == 0:
            n += 1
            x //= 3
        return n
    return v(z.numerator)-v(z.denominator)


def mod(z,m):
    return z.numerator*pow(z.denominator,-1,m) % m


def traces(row, k):
    """Compute sum_{j=1}^{L-1} row(zeta^j)/W(zeta^j)^i, 1 <= i <= k."""
    L = len(row)
    total = sum(row)
    row = [L*a-total for a in row]
    den = L
    for _ in range(k):
        # W h = L row, sum h = 0. First integrate the differences.
        left = list(accumulate(row))
        assert left[-1] == 0
        c0 = sum(left)
        right = list(accumulate(L*b-c0 for b in left))
        assert right[-1] == 0
        c1, rem = divmod(sum(right),L)
        assert rem == 0
        row = [-c1]+[b-c1 for b in right[:-1]]
        den *= L
        yield F(-L*c1,den)


def row_traces(d,n,row,k):
    L = 3**n
    assert len(row)==L and sum(row)==0
    N = 32*d*d
    h = next(j for j in range(L) if (N*pow(4,j,3*L))**2 % (3*L)==1)
    center = h*pow(2,-1,L) % L
    row = row[center:]+row[:center]
    assert row[1:] == row[:0:-1]
    B = [0]*L
    B[0] = 1
    for i in range(n-1,0,-2):
        r = 3**(i-1)
        B = [B[j]+B[(j+r)%L]+B[j-r] for j in range(L)]
    power = 3**(n//2)
    assert sum(B)==power
    coeff = F((-1)**(1+n//2),(2 if d==265 else 4)*power)
    G = [-coeff*z for z in traces(row,k)]
    R = [-z/power for z in traces(B,k-1)]
    return G,R


def project(n,G,R,a):
    depth = (n+1)//2
    out = [a]
    precision = [6 if n%2 else 5]
    assert val(G[0]-a) >= depth
    for j in range(1,len(G)):
        v = G[j]-sum(out[i]*R[j-1-i] for i in range(j))
        p = min(depth, min(precision[i]+val(R[j-1-i]) for i in range(j)))
        assert p>0 and val(v)>=0
        out.append(mod(v,3**p))
        precision.append(p)
    return out, precision


def generate():
    # Ascending input order is layer one through ten on 265, then on 1003.
    lines = [" ".join(map(str,solve()))]
    for d in (265,1003):
        D,w = kernel(d)
        lines.append(f"{D} {len(w)} 10")
        lines.extend(f"{u} {s}" for u,s in w)
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp)/'rows'
        subprocess.run(["c++","-std=c++17","-O3","-Wall","-Wextra","-Werror",
                        here/"rows.cpp","-o",exe],check=True)
        rows = subprocess.check_output([exe],input="\n".join(lines)+"\n",text=True)
    it = iter(rows.splitlines())
    for d in (265,1003):
        for n in range(1,11):
            row = list(map(int,next(it).split()))
            G,R = row_traces(d,n,row,5 if n>=9 else 2)
            print(d,n,*G,*R)
    assert next(it,None) is None


def read_traces(d):
    out = {}
    for line in (here/"traces.txt").read_text().splitlines():
        u,n,*v = line.split()
        if int(u)!=d:
            continue
        n = int(n)
        k = 5 if n>=9 else 2
        assert n not in out and len(v)==2*k-1
        out[n] = list(map(F,v[:k])),list(map(F,v[k:]))
    assert sorted(out)==list(range(1,11))
    return out


def check(d,a):
    rows = read_traces(d)
    b = mod(rows[10][0][0],243)
    assert a%3 and b%3
    print("d, A+ mod 729, A- mod 243",d,a,b)
    coeffs = {}
    for n,(G,R) in rows.items():
        leading = a if n%2 else b
        assert val(R[0])==-(n%2)
        c,p = project(n,G,R,leading)
        assert p[1]==(n+1)//2
        coeffs[n] = c,p
    prev = (0,0)
    for j in range(1,6):
        m = 3**j
        x,y = (coeffs[n][0][1] for n in (2*j-1,2*j))
        pair = (x*pow(a,-1,m)%m, y*pow(b,-1,m)%m)
        assert tuple(z%(m//3) for z in pair)==prev
        prev = pair
        print("modulus, layers, C2, normalized, det",m,[2*j-1,2*j],[x,y],list(pair),(x*b-y*a)%m)
    u,p = coeffs[9]
    v,r = coeffs[10]
    assert p==[6,5,4,3,2] and r==[5,5,5,4,4]
    f,q = [],[]
    for i in range(5):
        m = 3**(5 if i==0 else 6-i)
        f.append((u[i]-sum(f[j]*v[i-j] for j in range(i)))*pow(b,-1,m)%m)
        if i:
            q.append((u[i]*b-v[i]*a)%m)
    print("det W^2 through W^5",q)
    print("ratio W^0 through W^4",f)
    assert q[0]==81 and f[1]==81
    assert list(map(val,q))==([4,0,0,0] if d==265 else [4,1,0,0])
    assert [val(j*f[j]) for j in range(1,5)]==([4,0,1,1] if d==265 else [4,1,1,0])

    # Only now compare with the old PARI series.
    archive = here.parent/("quartic" if d==265 else "unit-tests")/"replay.txt"
    old, = [literal_eval(line.split(" [[",1)[0]) for line in archive.read_text().splitlines()
            if line.startswith(f"[{d},")]
    assert old[3][0]==a and old[3][1]%243==b and old[8]%243==q[0]
    assert [z%243 for z in old[6]]==[u[1],v[1]]
    h = (old[2][0]-3*pow(4,-1,243))%243
    assert (pow(4,2*h,729)*(32*d*d)**2-1)%729==0
    x,y = old[5]
    raw = (x*b-y*a)%243
    cond = (5-2*h)*a*b*pow(16,-1,243)%243
    assert raw%3 and cond%3 and (raw+cond)%243==q[0]
    print("old raw and conductor terms mod 243",raw,cond)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    if sys.argv[1:]==["--generate"]:
        generate()
    else:
        assert not sys.argv[1:]
        data = [tuple(map(int,line.split())) for line in (here/"anchors.txt").read_text().splitlines()]
        assert [d for d,a in data]==[265,1003]
        for d,a in data:
            check(d,a)
