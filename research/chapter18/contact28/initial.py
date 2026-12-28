import sys
sys.path.insert(0,'../contact27')
from seeds import machine, extend
from check import projection, values, paths, p


def initial(n=62):
    step,read,state = machine(n)
    seen = set()
    while state not in seen:
        seen.add(state)
        def walk(u,j):
            kids = step(u)
            if j<5:
                for k in (1,2):
                    yield from walk(kids[k],j+1)
            else:
                A=read(u)
                B=bytes((x-y)%3 for x,y in zip(read(kids[0]),A))
                yield bytes(A[18:45]),B[36:]
        yield list(walk(state,0))
        state=step(state)[0]
    assert state==step(state)[0]
