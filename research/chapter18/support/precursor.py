"""Reuse the normalized comparison of ../record/direct.py at D=243."""
import sys
from runpy import run_path
from pathlib import Path

first = run_path(str(Path(__file__).resolve().parents[1]/'record/direct.py'))['first']


def precursor():
    D=243
    A,B=(list(map(int,next(sys.stdin).strip())) for _ in range(2))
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
    for _ in range(4):
        print(next(sys.stdin).strip())
        precursor()
