"""Check every route by forward propagation of independent basis inputs."""
from pathlib import Path
exec(Path('scan.py').read_text().split('hist=Counter()')[0])
old=lib['previous']['cached']
stats=Counter()
for w,s,k,u in paths():
    stages=tuple((*u[i:i+2],lib['row'](u[:i+2])[1][0]) for i in range(15,len(u),2))
    end=3*k+(729 if k==531441 else 0)
    out=Counter()
    for i in range(2,len(stages)+1):
        # Here depth is zero, so run the old forward calculation
        # separately at each stage, including the empty suffix.
        x,y=old(stages[i:],0,3-u[0],2,0,())
        if i>2:
            A,B=lib['row'](u[:13+2*i])
            p,q,z=stages[i-1]
            t=B[1]+p*A[0]*A[1]
            lead=(-q*(t*t+z*p*A[1]**2),-p*A[1]**2+q*z**4)
        for side,f in enumerate((x,y)):
            for j,m in enumerate(f.x):
                if not m:continue
                scale=3**j
                if i==2:
                    for r,a in enumerate(data[w[:19]][side][:1+end//scale]):
                        if a:out[scale*r]+=a*m
                else:
                    power=3**(6+i+side+j-1)
                    if power<=end:
                        assert power==end
                        out[power]+=s*m*lead[side]
    assert [t for t,v in out.items() if v%3]==[end]
    assert out[end]%3==(2 if k==531441 else 1)
    stats[w[:19],end]+=1
print(sorted(stats.items()))
