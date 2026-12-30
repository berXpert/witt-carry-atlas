"""Check the scalar and two persistent joint minors by byte elimination."""
from itertools import product
import sys
from extract import CHAPTER, HERE, earlier
sys.path.insert(0, str(CHAPTER/'slotsreview'))
from audit import Elimination, minor


def check(n):
    j = (n-1)//2
    lines = earlier(n) if n<12 else (HERE/f'pairs{n}.txt').read_text().splitlines()
    if n>=12:
        f = [bytes((int(v)-1)%3 for v in r[::2]) for r in lines]
        proof = Elimination(f)
        assert proof.rank==len(f)
        minor('intercept '+str(n),f,proof)
    # Directly take the two last-trit moments. At even n also
    # take the square moment on the preceding trit.
    def moments(line):
        width = 3 if n%2 else 9
        for i in range(0,len(line),width):
            a = list(map(int,line[i:i+width]))
            sign = 1 if n%2 else -1
            yield sign*(sum(a[2::3])-sum(a[1::3]))%3
            yield -sign*sum(a)%3
    parents = [x for x in product(range(3),repeat=3) if x<tuple(-v%3 for v in x)]
    for seed in [(0,1,2,3,5,6,7,8,10),(0,1,3,4,5,6,10,11,12)]:
        rows = []
        for k in (0,1):
            for i in seed:
                for tail in product(range(3),repeat=j-3):
                    x = parents[i]+tail
                    p = int(''.join(map(str,x)),3)
                    q = int(''.join(str(-v%3) for v in x),3)
                    rows.append(bytes((a-b)%3 for a,b in zip(
                        moments(lines[p][k::2]),moments(lines[q][k::2]))))
        proof = Elimination(rows)
        assert len(rows)==len(rows[0])==proof.rank and proof.det==2
        print(n,'parents',*seed,'size',len(rows),'det',proof.det)


if __name__=='__main__':
    assert __debug__
    for n in range(7,14):
        check(n)
