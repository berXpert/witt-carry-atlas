"""Independent plus quadratic anchor via the level-96 second moment alone."""
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / "unit-tests"))
from logs import n, m, width, mask, kernel, logarithm, series, moments, pieces


def anchor(d,data):
    states,index,_,y = data
    D,weights = kernel(d)
    den = pow(D,-1,m)
    assert (n,m,width)==(20,3**13,104)
    total = 0
    for u,chi in weights:
        for j in range(3):
            if (u*den+j)%3==0:
                continue
            for sign,key,(a,b,c,t) in pieces((u,1,D,0), j, states):
                inv = pow(a,-1,m)
                z = logarithm((u*den+b*inv)%m)
                r = (t*D+u*c)*pow(b*D+u*a,-1,m)%m
                for i,(v,w) in enumerate(zip(series(r),series(c*inv%m)),1):
                    z += ((v-w)%m) << (width*i)
                square = z*z
                for i in range(index[key],index[key]+n+1):
                    total -= sign*chi*(square & mask)*y[i]
                    square >>= width
    assert total%9==0
    scale = (8 if D==d else 16)*(logarithm(4)//3)**2
    return total//9*pow(scale,-1,729)%729


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    data = moments(n)
    for d in (265,1003):
        print(d,anchor(d,data))
