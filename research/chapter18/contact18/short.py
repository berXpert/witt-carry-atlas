"""Small tie, then upper bounds imported from matching decoders."""
from runpy import run_path
from collections import Counter

if not __debug__:
    raise RuntimeError('enable assertions')
r=run_path('../realize/predict.py')
counts=Counter()
for i,(w,a,b) in enumerate(r['collect']()):
    k=b[0]
    if not k or int(w[-1])==k:
        continue
    y=[(v-k*u)%3 for v,u in zip(b,r['mul'](a,a,45))]
    first=next((j for j,v in enumerate(y) if j!=27 and v),45)
    counts[first]+=1
    if first==44:
        print('target degree',i//128,w,y[44])
assert i+1==78*128
assert max(counts)<44
print(sorted(counts.items()))
for j,endpoint in enumerate([1249,3766,11290,33862,101578,304726,914170],4):
    m=3**j
    bound=endpoint-10*m
    assert bound+1<=17*m//3-1 and bound<152*m//27
    print(2*j+1,m,bound,152*m//27)

# The leading slots are independent of initial zeros.
api=run_path('../support/check.py')
for j in (3,4):
    orders=Counter()
    for w,a,b in api['histories'](j):
        s=b[0]
        if not s:
            continue
        x=s*a[0]%3
        f=[0]+[(s*v+a[0]*p)%3 for p,v in zip(a[1:],b[1:])]
        if any((v-s*p+x*r)%3 for v,p,r in zip(f[1:]+[0],a,f)):
            continue
        g=[(a[0]*p+r)%3 for p,r in zip(a,f)]
        k=0
        while sum((-1)**i*v for i,v in enumerate(g))%3==0:
            k+=1
            for i in range(1,len(g)):
                g[i]=(g[i]-g[i-1])%3
            assert g.pop()==0
        orders[k]+=1
    assert max(orders)<=2
    print(j,'multiplicities',sorted(orders.items()))
