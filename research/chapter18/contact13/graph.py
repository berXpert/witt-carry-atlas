"""Direct ghost test of the linear graph criterion at levels eight and nine."""
from check import load, root
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from pathlib import Path
import sys

here = Path(__file__).resolve().parent


def read(row):
    w,s,r,h,c = row
    s,r,h,c = map(int,(s,r,h,c))
    m = 3**(len(w)//2)
    D = m//3
    scale = D//2187
    n = m+459*scale
    _,(a,b) = next(load(sys.argv[1],{w:4*m+n}))
    assert not any(a[:2*m]) and not any(b[:4*m]) and b[4*m]==s
    A = a[2*m:2*m+n+1]
    B = b[4*m:]
    assert A[0] and not any(A[1:2*D]) and not any(B[1:2*D])
    assert all(i%9==0 or not (x or y) for i,(x,y) in enumerate(zip(A,B)))
    eps = A[0]*s%3

    def parts(j):
        linear = eps*(s*B[m+j]-A[0]*A[m+j])%3
        i = m+j//3
        cubed = (s*B[i]+A[0]*A[i])%3 if j%3==0 else 0
        return linear,cubed

    # Below m the only other contribution is the constant eps at degree zero.
    assert (eps+sum(parts(-m)))%3 == 0
    assert all(sum(parts(j))%3==0 for j in range(1-m,0))
    nz = {j:sum(parts(j))%3 for j in range(n-m+1) if sum(parts(j))%3}
    assert min(nz)==r and nz[r]==h and -eps*h%3==c
    if scale==1:
        t = w if w[0]=="1" else w.translate(str.maketrans("12","21"))
        i,j = int(t[6]),int(t[10])
        if t.startswith("11"):
            assert t == f"11{t[2]}211{i}211{j}121222"
            q = (1+i-j)%3
            last = -j%3
        else:
            assert w==t and t==f"1221121111{j}121222"
            q,last = -j%3,0
        assert nz=={k:v for k,v in [(243,q),(405,q),(459,last)] if v}
    else:
        assert nz=={1377:eps}
    J = 27*D+r
    ratio = Fraction(J,1134*D)
    assert ratio <= Fraction(1102,45927)
    return w, *(''.join(map(str,parts(i*scale))) for i in (243,405,459)), J,c,ratio


if __name__=="__main__":
    rows = []
    for path,cut in [(root/"contact12/expected.txt",243),(here/"expected.txt",1377)]:
        rows += [line.split() for line in path.read_text().splitlines()[2:-1]
                 if int(line.split()[2])>=cut]
    assert len(rows)==30
    print("word linear/cube pairs at scaled 243 405 459 J normalized-lead ratio")
    with ThreadPoolExecutor(4) as pool:
        for result in pool.map(read,rows):
            print(*result,flush=True)
