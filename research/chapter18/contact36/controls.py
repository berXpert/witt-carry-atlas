"""Same relative class at six units, different classes after a common pair."""
from census import machine, sub, scale, graph, val, mul

step,read,state=machine(323)


def control(n):
    w='0'*n+'1111101'
    u=state
    for a in w:
        u=step(u)[int(a)]
    g=bytes(read(u))[36:72]
    v=step(step(u)[2])[1]
    A=bytes(read(v))
    X=bytes(read(step(v)[0]))
    B=sub(X,A)
    assert A[108]==B[216]==2
    E=sub(scale(B,2),mul(A,A,324))
    H=graph(scale(X[108:216],2),E,bytes(540))[0]
    return w,g,H


a,b=map(control,(8,9))
assert a[1]==b[1] and a[1][0]==2
assert val(a[2])==val(b[2])==36
d=val(sub(a[2],b[2]))
assert 756+d==828
for w,g,H in (a,b):
    print(w+'21',756+d,H[d])
