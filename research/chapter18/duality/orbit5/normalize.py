"""Residue calculation of the normalized noncube coefficients."""
import numpy as np
from rows import mul


def diagonal(p,u):
    # Return [t^k] p*u^k. Split k into its three residue classes.
    n=len(p)
    if n==1:
        return p
    out=np.empty_like(p)
    for r in range(min(3,n)):
        if r:
            p=mul(p,u[:n],n)
        out[r::3]=diagonal(p[r::3],u)
    return out


def normalize(e,h,i,j):
    n=len(h)
    order=3
    while order<n:
        order*=3
    def power(v,k):
        a=np.zeros(n,dtype=np.int32)
        a[0]=1
        while k:
            if k%2:
                a=mul(a,v,n)
            k//=2
            v=mul(v,v,n)
        return a
    inverse=power(e[:n]*int(e[0])%3,(-pow(i,-1,order))%order)
    a=power(inverse,j%order)
    indices=(np.arange(n)+j)%3
    return diagonal(mul(h*indices%3,a,n),inverse)*indices%3
