"""Certificate for the dense coefficient of the last probe. See README.md."""
from math import comb
from collections import defaultdict
H=12
LOW_BITS=sum(4**i for i in range(2,12))
# two bits per variable
def add(out,p,c=1,shift=0):
    for (z,v),a in p.items():
        if z+shift<=H:
            out[z+shift,v]+=c*a

def mul(p,q,L):
    if len(p)>len(q):p,q=q,p
    ans=defaultdict(int)
    groups=[[((h,u),b) for (h,u),b in q.items() if h<=j] for j in range(L+1)]
    for (z,v),a in p.items():
        if z>L:continue
        for (h,u),b in groups[L-z]:
            d=z+h
            if d>L:continue
            # drop any high exponent >2, and X2 powers >=2
            if ((v>>2)&3)+((u>>2)&3)>1:continue
            x=v&3
            y=u&3
            w=v+u
            if x+y>2:
                d+=4
                w-=2
                if d>L:continue
            # overflow to 3 or 4 in a higher digit
            if ((v & u & (2*LOW_BITS)) or
                (w & (w>>1) & LOW_BITS)):
                continue
            ans[d,w]+=a*b
    return {k:v%27 for k,v in ans.items() if v%27}

def power(p,l,L):
    if not l:return {(0,0):1}
    if l==1:return p
    u=power(p,l//2,L)
    v=mul(u,u,L)
    return mul(v,p,L) if l%2 else v

def digit(i):return {(0,4**(i-1)):1}

def reduce(p):
    assert all(a%9==0 for a in p.values())
    return {k:a//9%3 for k,a in p.items() if a%27}

A={}
B={}
for m in range(1,13):
    a=defaultdict(int)
    b=defaultdict(int)
    # Work with nine times the recurrence, reducing modulo 27.
    for j in range(1,min(H+2,3**m)):
        a[j-1,0]=-9*comb(3**m,j)//3**m
    for k in range(1,min(m,3)):
        i=m-k
        q=3**k
        C=A[i].copy()
        if i>1:C.update(digit(i))
        add(a,power(C,q,H-q+1),-9//q,q-1)
        if i==1:
            for l in range(1,q):
                s=q-1-2*k+4*((l-1)//2)
                if s<=H:
                    v=power(C,q-l,H-s)
                    add(b,mul(v,power(digit(1),1+(l-1)%2,H),H-s),-9//q*comb(q,l),s)
        else:
            for l in range(1,q+1):
                s=q-1-2*k+2*(i-1)*(l-1)
                if s>H:break
                add(b,mul(power(C,q-l,H-s),power(B[i],l,H-s),H-s),-9//q*comb(q,l),s)
    A[m]=reduce(a)
    B[m]=reduce(b)
    # Read before trimming. X_m and X_(m-1) are absent.
    if m>=4:
        e=4+sum(2*4**(j-1) for j in range(3,m-1))
        pair=B[m].get((10,e+2),0), B[m].get((12,e+1),0)
        print(m-1,*pair,flush=True)
        assert any(pair)
        if m>=10: assert pair==(0,(-1)**(m+1)%3)
    if m>=8:
        def keep(z,v):
            return all(v//4**(j-1)%4==2 for j in range(3,m-(H-z)//2))
        B[m]={k:v for k,v in B[m].items() if keep(*k)}
    if m>=10:
        # The two most recent states suffice for induction.
        assert A[m]=={(z,v*4):a for (z,v),a in A[m-1].items()}
        assert B[m]=={(z,(v%16)+32+4*(v-v%16)):3-a for (z,v),a in B[m-1].items()}
