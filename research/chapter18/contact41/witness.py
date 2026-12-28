"""Direct composition certificates from integer ghosts."""
import sys
sys.path.insert(0,'../contact40')
from joint import data,compose,step,hit,direct,search,verify

w,z='21121012212','012212012211'
k,H,R,E=data(w)
l,G,S,F=data(z)
assert k==l==190
d=2268+k
N=len(R)
assert N==134
for name in (w,z):
    print(name)
    for suffix in ('21','22'):
        i,c=hit(direct(name+suffix,486))
        print(suffix,6804+i,c)

for seed in [[2,0,2,2,1],[2,0,2,2,1,0,2,2,0,2,0,2,2,0,2,0,2,1]]:
    goal=compose(G,d,[1],N,True)
    X=compose(H,d,[1],N,True)
    U=bytes([1]+[0]*(N-1))
    for i in range(1,N):
        a=seed[i-1] if i<=len(seed) else (goal[i]-X[i])*X[0]*d%3
        X=step(X,d,i,a)
        U=step(U,1,i,a,False)
    print('unit',''.join(map(str,U)))
    lengths=[]
    for A,B,m,proj in [(H,G,d,True),(R,S,1620,False),(E,F,648+k,True)]:
        a=compose(A,m,U,N,proj)
        b=compose(B,m,[1],N,proj)
        lengths.append(next((j for j in range(N) if a[j]!=b[j]),N))
    print('equal lengths',*lengths)
    assert lengths==([134,121,121] if len(seed)==5 else [6,134,6])

assert not search(data('11111012211'),data('11122012212'))
verify('00022221012212','011212012211')
