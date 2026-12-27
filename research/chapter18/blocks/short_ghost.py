#!/usr/bin/env python3
"""Standalone tiny ghost oracle for predict.py. Same input protocol as fast_suffix."""
import sys

def mul(a,b,mod):
    n=len(a)
    width=((n*mod*mod).bit_length()+7)//8
    def pack(r):
        return int.from_bytes(b''.join(c.to_bytes(width,'little') for c in r),'little')
    x=pack(a)
    h=(x*(x if a is b else pack(b))).to_bytes(2*n*width,'little')
    return [int.from_bytes(h[i:i+width],'little')%mod for i in range(0,n*width,width)]

def ghost(w,cap):
    # Rows are the current 3-power lifts of the Witt coordinates.
    powers=[[1,1]+[0]*(cap-1)]
    for i,c in enumerate(w+'00',1):
        total=[0]*(cap+1)
        q=3**i
        for j,row in enumerate(powers):
            mod=3**(i-j+1)
            powers[j]=mul(row,mul(row,row,mod),mod)
            for d,r in enumerate(powers[j]): total[d]+=r*3**j
        if q<=cap:total[q]-=1
        assert all(v%q==0 for v in total[1:])
        current=[int(c)]+[(-v//q)%3 for v in total[1:]]
        powers.append(current)
        if i==len(w)+1:A=current
    return A,[(b-a)%3 for a,b in zip(A,current)]

if __name__=='__main__':
    for line in sys.stdin:
        w,n,count=line.split()
        assert count=='2' and int(n)<1000
        print(*(''.join(map(str,r)) for r in ghost(w,int(n))))
