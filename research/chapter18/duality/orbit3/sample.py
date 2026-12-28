"""Run from contact-class with the absolute path of K1's ghost executable."""
import sys
from json import dumps

sys.path.insert(0, '.')
from replay import graph, predict

if not __debug__:
    raise RuntimeError("enable assertions")

for n in (5, 7, 9):
    count = 0
    for p in predict.words(n):
        if predict.slots(p)[1][0]:
            for z in range(5):
                w = '0'*z+p
                x, s, e, h, _ = graph(w)
                assert h
                def projected(v):
                    return sorted((i, a) for i, a in v.items() if i % 3 and a)
                print(dumps([w, x, s, min(h), projected(e), projected(h)]))
                count += 1
    assert count == {5:120, 7:400, 9:1760}[n]
