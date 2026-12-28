import sys
from contextlib import redirect_stdout
from io import StringIO
sys.path.insert(0,'../contact28')
from compare import selections, rows, values, projection
from initial import initial

degrees = (18,24,26,27,28,29,30,31,32,33)


def data():
    states = list(initial(33))
    assert len(states)==13 and all(t==states[1] for t in states[1:])
    labels = [tuple(a[j-18] for j in degrees) for t in states[:2] for a,b in t]
    assert len(set(labels))==64
    for t in states[:2]:
        for a,b in t:
            assert all(i+18 in degrees or not v for i,v in enumerate(a)) and not b
    return labels


def tables():
    states = rows()
    result = [{} for _ in range(64)]
    with redirect_stdout(StringIO()):
        for i,w,n,quiet in selections():
            terms = projection(w)
            for z in (0,1):
                v = values(states[z][70*i:70*i+70],terms)
                result[32*z+i//16][w[5:]] = v[0] if v else (52,0)
    assert sum(map(len,result))==16384
    return result
