# Reversed ghosts scaled by 256. Radix 2^32 prevents convolution overflow.
from itertools import combinations
def windows(limit):
    N=limit+248
    unit=((1<<(32*N))-1)//(2**32-1)
    mask=unit*511
    parity=unit*256
    A=256<<32
    state=[[] for _ in range(128)]
    for j in range(1,limit+1):
        if j<=17:
            A=(A+((A*A)>>(10-j) if j<10 else ((A*A)&mask)<<(j-10)))&mask
        rows=[]
        for w,old in enumerate(state):
            rhs=-A+unit*(1<<22)
            if (1<<j)<N and j<=8:rhs+=1<<(32*(1<<j)+8-j)
            for i in range(1,min(j,7)+1):
                rhs+=((w>>(7-i)&1)<<(32*(1<<j)+8+i-j)) if (1<<j)<N else 0
            for h,x in enumerate(old,1):
                old[h-1]=x*x&mask
                rhs-=old[h-1]<<(8-h)
            assert not (rhs&(unit*255))
            x=(rhs&parity)>>8
            old.insert(0,x)
            del old[8:]
            if j in (11,108):
                rows.append([(x>>(32*(j+1+s)))&1 for s in range(247)])
        if j in (11,108):yield j,rows
