from itertools import product
import subprocess,sys

def rank(a,p,j):
    w=len(a)//p**j
    pivot={}
    for i in range(0,len(a),w):
        f=list(map(int,''.join(a[i:i+w])))
        for k in range(len(f)):
            if not f[k]: continue
            if k not in pivot:
                pivot[k]=[v*pow(f[k],-1,p)%p for v in f]
                break
            f=[(x-f[k]*y)%p for x,y in zip(f,pivot[k])]
    return len(pivot)
for p,last in [(2,10),(5,5)]:
 for n in range(1,last+1):
    a=subprocess.check_output([sys.argv[1],str(p),str(n)],text=True).split()
    assert len(a)==len(set(a))==p**n
    r=[rank(a,p,j) for j in range(1,n+1)]
    expected=[min(p**j,j+1+(p**(n-j)-1)//(p-1)) for j in range(1,n)]+[n]
    if (p,n)==(2,3):
        assert a==["111","110","100","101","011","010","000","001"]
        expected[1]=3
    assert r==expected
    print(p,n,*r,flush=True)
