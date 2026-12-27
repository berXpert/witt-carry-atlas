"""Use with compiled fast_suffix, or pass --precursor to read the larger check."""
from pathlib import Path
from runpy import run_path
import sys
api=run_path(str(Path(__file__).resolve().parents[1]/'nine/check.py'))
load, first, power, mul, total, shift = (api[k] for k in ('load','first','power','mul','total','shift'))


def direct(binary):
    D=729
    print("prefix d alpha e beta")
    for T in ['121212121111122','121212121111111']:
        rows=load(binary,{T[:j]:15*D for j in range(9,16)})
        for w,(A,B) in rows:
            print(w,*first(A),*first(B))
        s=first(B)[1]
        assert first(A)==(6*D,-1) and first(B)[0]==12*D
        g=[s*(a+b)%3 for a,b in zip(A[6*D:9*D],B[6*D:9*D])]
        E=total((s,B[12*D:15*D]),(-1,power(A[6*D:9*D],2)))
        assert first(E)==(2*D,s)
        e=E[2*D:]+[0]*(2*D)
        H=total((1,power(g,7)),(1,power(e,3)),(1,shift(mul(power(g,5),e),2*D)))
        assert len(H)==3*D and not any(H)
        print(T,"E",14*D,s,"H zero through",45*D-1,"J >=",27*D)


def precursor():
    D=729
    A,B=(list(map(int,line.strip())) for line in sys.stdin)
    assert len(A)==len(B)==265*D+1
    m,a=first(A)
    n,b=first(B)
    assert (m,n)==(234*D,216*D)
    print("precursor",m,a,n,b)
    # A(v00) agrees with A+B here. Only 1/3 as many terms of A enter.
    x=[(l+r)%3 for l,r in zip(A[n:],B[n:])]
    y=A[m:m+(len(x)-1)//3+1]
    # Power uses scalar packing over the whole window.
    def packed(poly,n,modulus):
        if n==1:
            return poly
        if n%3==0:
            result=[0]*len(poly)
            result[::3]=packed(poly[:(len(poly)+2)//3],n//3,3)
            return result
        def enc(p):
            assert 4*len(p)<2**24
            z=bytearray(3*len(p))
            z[::3]=bytes(p)
            return int.from_bytes(z,"little")
        buf=(enc(poly)*enc(packed(poly,n-1,3))).to_bytes(6*len(poly),"little")
        return [sum(buf[j:j+3])%3 for j in range(0,3*len(poly),3)]
    diff=packed(x,26,3)
    yy=packed(y,8,3)
    for j,t in enumerate(yy):
        diff[3*j]=(diff[3*j]-t)%3
    print("read through",len(x)-1)
    print("J and normalized leading",first(diff))

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    if sys.argv[1]=="--precursor":
        precursor()
    else:
        direct(sys.argv[1])
