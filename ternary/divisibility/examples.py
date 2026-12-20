"""Independent ghost recursion. Compute all terminal zero extensions of each stem together."""
import csv
from collections import defaultdict
def responses(word,K):
    N=len(word)+2
    powers=[1]
    for i in range(N+1):powers.append(3*powers[-1])
    bits=((K+1)*powers[-1]**2).bit_length()
    low=(1<<((K+1)*bits))-1
    mask=(1<<bits)-1
    def mul(a,b,m):
        p=a*b & low
        return sum(((p>>(j*bits)&mask)%m)<<(j*bits)for j in range(K+1))
    arr=[1+(1<<bits)]
    for i,b in enumerate(word+'00',1):
        for j,z in enumerate(arr):
            if z:
                m=powers[i-j+1]
                arr[j]=mul(mul(z,z,m),z,m)
        q=powers[i]
        coeff=[0]
        for k in range(1,K+1):
            val=int(k==q)-sum(powers[j]*((v>>(k*bits))&mask) for j,v in enumerate(arr) if v)
            assert val%q==0
            coeff.append((val//q)%3)
        arr.append(int(b)+sum(c<<(k*bits)for k,c in enumerate(coeff)))
        yield coeff
def order(a):
    return next((i for i,c in enumerate(a) if c),len(a))
for w,d,e in [('1',2,4),('11',5,6),('12',4,6),('111',6,15),('101',4,8),('1011',12,12),('10110',13,36),('101100',13,36),('101101',26,36),('1011001',26,52)]:
 a,b=list(responses(w,e))[-2:]
 got=order(a),order([(j-i)%3 for i,j in zip(a,b)])
 print(w,*got)
 assert got==(d,e)
