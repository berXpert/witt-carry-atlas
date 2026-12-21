"""Independent checks for the cycle-free 10.2 proposal. Python 3.10+."""
import csv
from fractions import Fraction as Q
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")


def rows():
    result = {}
    with Path(__file__).with_name("exits.csv").open() as stream:
        for r in csv.DictReader(stream):
            w = r["pattern"]
            assert w.startswith("E") and set(w) <= {"E", "F"} and w not in result
            lo, hi = Q(4), Q(28,5)
            for letter in reversed(w):
                u,v = (8,3) if letter=="F" else (28,6)
                lo,hi = (lo+u)/v, (hi+u)/v
            assert Q(9,2)<lo<hi<6
            A,B,D = 27,0,int(r["divisor"])
            path = r["inverse_steps_between_swaps"].split()
            assert 1<=len(path)<=14
            for block in path:
                k = int(block[1:])
                assert k>0 and block[0] in "EF"
                c,t = (16,2**(k-1)) if block[0]=="F" else (18,2**k)
                for x in (lo,hi):
                    z = A/x+B
                    assert 4<z<6 and (3*z<16 if c==16 else 3*z>16)
                    assert 2<=t*(c-3*z)<4
                A,B = 3*t*A, 3*t*B+8-c*t
            assert (A,B)==(int(r["A"]),int(r["B"]))
            assert D in (32,64) and (A+4*B)%D==0 and (8*B)%D==0
            for x in (lo,hi):
                assert Q(9,2)<A/x+B<6 and 0<A+B*x<D
            result[w] = A,B,D
    assert len(result)==52
    return result


def cover(table, prefix="E"):
    for pattern in table:
        if prefix.endswith(pattern):
            return [(prefix,pattern)]
    assert len(prefix)<16, prefix
    return cover(table,prefix+"E")+cover(table,prefix+"F")


def step(x):
    assert 4<x<6 and x!=Q(16,3)
    c = 16 if 3*x<16 else 18
    delta = c-3*x
    h = 0
    while delta<2:
        delta *= 2
        h += 1
    assert 2<=delta<4
    return c,h,8-delta


def test_segment(a,b,table):
    """Run one bounded segment at odd b. Fractions may be unreduced."""
    if b%2==0:
        # The same input has base b/2 with one extra power of two.
        return 'even base',0
    path = ""
    starts = []
    for i in range(12*b+64):
        x = Q(a,b)
        assert 4<x<=6
        if x in (6,Q(16,3)):
            return 'endpoint',i
        if a%8==0 and 2*x>9:
            assert 0<a//8<b and 27/x==Q(27*b,8*(a//8))
            return 'eight',i+1
        c,h,y = step(x)
        if a%8==4 and x<=Q(28,5) and (c,h) in ((16,0),(18,1)):
            letter = 'F' if c==16 else 'E'
            if path or letter=='E':
                path += letter
                starts.append(a)
                # A prefix can exit the permitted interval at its last step.
                if y<=Q(28,5):
                    for w,(A,B,D) in table.items():
                        if path.endswith(w):
                            s = starts[-len(w)]
                            n = A*b+B*s
                            assert n%D==0 and 0<n//D<b and Q(9,2)<Q(n,s)<6
                            return 'certificate',i+16
                    assert len(path)<16
        a = 8*b-(2**h)*(c*b-3*a)
        assert Q(a,b)==y
    raise AssertionError("segment exceeded budget")


if __name__ == '__main__':
    from collections import Counter
    t = rows()
    leaves = cover(t)
    assert {p for w,p in leaves}==set(t)
    assert sum(2**(16-len(w)) for w,p in leaves)==32768
    print(len(t),'rows,',2*len(t),'divisibility tests,',len(leaves),'leaves,',
          2*len(leaves)-1,'nodes, maximum length',max(len(w) for w,p in leaves))
    x = Q(81,16)
    for end in (Q(19,4),Q(9,2),Q(11,2),5,6):
        x = step(x)[2]
        assert x==end
    counts = Counter()
    for b in range(1,257):
        for a in range(4*b+1,6*b+1):
            kind,cost = test_segment(a,b,t)
            assert cost<=12*b+64
            counts[kind]+=1
    print(sum(counts.values()),'unreduced inputs, one segment each:',dict(counts))
