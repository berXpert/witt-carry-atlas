"""Explicit collisions on the whole low action, checked on an affine basis."""
from pathlib import Path
exec(Path('action45.py').read_text().split('for j in range(1,15)')[0])

def path(s):
    r={28,29,30,31}
    for p in map(int,s):
        r={j for i in r for j in rows[i] if (states[i][0]-states[j][0])%3==p}
    return r

def value(s,a):
    z=1
    for p in map(int,s):a,z=advance(a,z,p)
    assert z==2
    return a

assert path('21')==set(range(28,32))
for N in (1,3,9,27):
    u='21'*N+'1121'
    v='1121'+'12'*N
    assert u!=v and path(u)==path(v)==set(range(40,44))
    m=2*N
    for i in range(-1,2*m):
        a=[(0,0)]*m
        if i>=0:a[i//2]=(1-i%2,i%2)
        x,y=value(u,a),value(v,a)
        assert x[:-1]==y[:-1] and tuple((b-a)%3 for a,b in zip(x[-1],y[-1]))==(1,1)
    print(N,len(u),m-1,m,'basis plus zero',2*m+1)
