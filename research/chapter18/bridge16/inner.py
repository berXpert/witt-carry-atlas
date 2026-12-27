"""Evaluate the last-window hypothesis on short stems with integer ghosts."""
from itertools import product
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError("enable assertions")


def pack(trits):
    return int.from_bytes(bytes(b for t in trits for b in (t,0,0,0)), 'little')


def unpack(value, size):
    low = value % (1 << (32*size))
    data = low.to_bytes(4*size,'little')
    return [int.from_bytes(data[i:i+4],'little')%3 for i in range(0,4*size,4)]


for z,e,j in product(range(2),'12','12'):
    stem = '0'*z+'2111'+e+'212211212'+j
    a,b = check_output([sys.argv[1]],input=f'{stem} 15307 2\n',text=True).split()
    p = unpack(pack(map(int,a))**2,15308)
    b = list(map(int,b))
    assert not any(p[:8748]) and not any(b[:8748])
    for k in (1,2):
        y = [(u-k*v)%3 for u,v in zip(b,p)]
        q = [k*(u-v)%3 for u,v in zip(unpack(pack(p)**2,24056),
                                         unpack(pack(y)**2,24056))]
        i = next(i for i in range(len(q)) if i%3 and q[i])
        print(stem,k,i,q[i])
        assert (i,q[i])==((22600 if z else 22846),1)
