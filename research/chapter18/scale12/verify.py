"""Compare both enumerations and isolate the two offsets at the endpoint."""
from direct import api, load, root, scalar
from ast import literal_eval
import sys


def verify(driver):
    here = root/'scale12'
    direct = (here/'direct.txt').read_text().splitlines()
    rows = (here/'zeros.txt').read_text().splitlines()
    unit = literal_eval(direct[2])
    assert rows[2] == direct[2]
    assert sum(n for r,n in unit if r<=11056)==8128
    assert sum(n for r,n in unit if r>=11096)==2752
    all_rows = literal_eval(rows[4])
    assert sum(n for _,n in all_rows) == 295*10880
    assert all_rows[-1] == (11290,8)
    print('complete unit histogram agrees, zero-prefix maximum',all_rows[-1])
    jobs = {line.split()[0][:11]:1570 for line in direct[3:]}
    assert len(jobs)==4
    for w,(X,W) in load(driver,jobs):
        p = api['arc']['power'](X[486:],2,3)
        v = W[972:]
        assert next((i,x) for i,x in enumerate(p) if i%3 and x)==(271,1)
        assert next((i,x) for i,x in enumerate(v) if x)==(327,2)
        assert not any(x for i,x in enumerate(v) if i%3)
        print(w,'P noncube 271 / W leading 327 / W noncube absent')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    scalar()
    verify(sys.argv[1])
