"""Degree 62 at five units suffices for the positive graph projection."""
from itertools import product
from runpy import run_path

base = run_path('../realize/predict.py')
machine, cube, mul = (base[k] for k in ('machine','cube','mul'))
pairs = list(product((1,2),repeat=2))


def extend(A,B,m,a,b):
    # Widths are counts, not inclusive bounds.
    n = len(A)
    assert n == len(B) == {9:27,27:45}[m]
    nx = 2*m+n
    ny = 45 if m == 9 else 133
    U = bytes((x-a*y)%3 for x,y in zip(B,mul(A,A,n)))
    X = bytearray(cube(A,nx))
    Y = bytearray(cube(U,ny))
    fourth = mul(cube(A,n),A,n)
    for i,(v,w) in enumerate(zip(fourth,mul(U,U,n)),2*m):
        X[i] = (X[i]+a*v-b*w)%3
    if nx > 4*m:
        for i,v in enumerate(mul(fourth,A,nx-4*m),4*m):
            X[i] = (X[i]+v)%3
    for i,v in enumerate(mul(Y,U,ny-4*m),4*m):
        Y[i] = (Y[i]+b*v)%3
    return bytes(X),bytes(Y)


def rows():
    step,read,state = machine(62)
    seen = set()
    states = []
    while state not in seen:
        seen.add(state)
        data = bytearray()
        def visit(node,j):
            kids = step(node)
            if j < 5:
                for b in (1,2):
                    visit(kids[b],j+1)
                return
            A = read(node)
            B = bytes((x-y)%3 for x,y in zip(read(kids[0]),A))
            assert not any(A[:18]) and not any(B[:36])
            for a,b in pairs:
                P,Q = extend(A[18:45],B[36:],9,a,b)
                for c,d in pairs:
                    X,Y = extend(P,Q,27,c,d)
                    data.extend(X[81:])
                    data.extend(Y[81:])
        visit(state,0)
        assert len(data) == 512*70
        states.append(bytes(data))
        state = step(state)[0]
    assert step(state)[0] == state
    return states
