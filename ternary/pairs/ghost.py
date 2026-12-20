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
def check():
    req=defaultdict(list)
    for row in csv.DictReader(open('attainable-pairs.csv')):
        w=row['interior'];req[w.rstrip('0')].append((w,int(row['d']),int(row['e'])))
    for row in csv.DictReader(open('first-orders.csv')):
        if row['attainable']=='yes':
            w=row['interior'];req[w.rstrip('0')].append((w,int(row['d']),0))
    for stem,tests in req.items():
        wmax=max((w for w,d,e in tests),key=len)
        K=max(max(d,e)for w,d,e in tests)
        res=list(responses(wmax,K))
        for w,d,e in tests:
            a=res[len(w)]
            assert order(a)==d,(w,d)
            if e:
                assert order([(b-c)%3 for b,c in zip(a,res[len(w)+1])])==e,(w,e)
    print('Ghost checks passed',sum(map(len,req.values())))
if __name__=='__main__':check()
