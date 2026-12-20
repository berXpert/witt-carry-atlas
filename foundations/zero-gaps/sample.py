from certificate import certificate
from fastcert import fast_rows
from tails import run
for p,K,g0 in [(2,64,4),(3,240,2),(5,200,1),(7,200,1)]:
    for g in range(g0+1):
        w=[1,1]+[0]*g
        d,E,ok=certificate(p,w,K)
        assert (d,E,ok)==certificate(p,w,K,fast_rows)
        print(p,w,d,E,ok,flush=True)
    assert ok
w=[1,2,2,0,2,2]
for g in range(3):
    d,E,ok=certificate(3,w+[0]*g,1100 if g==2 else 150,fast_rows)
    print(3,w+[0]*g,d,E,ok,flush=True)
assert ok and E[0]==108 and d==39
for g in range(1,9):
    v=next(run(3,w+[0]*g+[1,0,2,2],0,507))
    d=next(i for i,x in enumerate(v) if x)
    print('gap',g,'order',d,flush=True)
    assert d==[324,498,507,507,507,507,507,507][g-1]
