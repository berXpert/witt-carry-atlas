"""Integrate the leading log moment independently of the point calculations."""
import sys
from math import factorial
from points import signed, inputs

sys.path.insert(0,str(signed/"unit-tests"))
from logs import kernel, logarithm, moments, pieces, series, n, m

precision = 3**10
width = ((n+1)*m*m).bit_length()
mask = (1 << width)-1
assert n==20 and m==3**13


def integrate(d,r,data):
    states,index,x,y = data
    D,weights = kernel(d) if d!=1 else (1, [(0,1)])
    den = pow(D,-1,m)
    e = 1 if D%3 == 1 else -1
    plus = minus = 0
    for u,chi in weights:
        for j in range(3):
            if (u*den+j)%3 == 0:
                continue
            for sign,key,(a,b,c,h) in pieces((u,1,D,0),j,states):
                inv = pow(a,-1,m)
                v = (u*den+b*inv)%m
                t = c*inv % m
                s = (h*D+u*c)*pow(b*D+u*a,-1,m)%m
                z = logarithm(v)
                for i,(l,k) in enumerate(zip(series(s),series(t)),1):
                    z |= ((l-k)%m) << (width*i)
                digits = z**r
                off = index[key]
                a0 = b0 = 0
                for k in range(off,off+n+1):
                    w = digits & mask
                    a0 += w*y[k]
                    b0 += w*x[k]
                    digits >>= width
                plus -= sign*chi*a0
                minus -= sign*chi*e*b0
    power = 3**r
    assert plus%power == minus%(3*power) == 0
    scale = pow((4 if D==d else 8)*factorial(r)*(logarithm(4)//3)**r,-1,precision)
    return [d,plus//power*scale%precision,minus//(3*power)*scale%precision]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("enable assertions")
    data = moments(n)
    for d,(_,pts) in inputs().items():
        print(integrate(d,len(pts),data),flush=True)
