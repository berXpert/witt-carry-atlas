"""Cross-check the return law directly on earlier atlas levels."""
from collections import Counter
from pathlib import Path
import sys

from trace import load, data


def delay(A,n,i,a,b):
    m = A[n][i][0]
    new,j,tau = data(A[n+2][9*i+3*a+b])
    assert new == 3*m and tau
    return j-6*m


def compare(A):
    counts = Counter()
    for n in range(2,10):
        for i,row in enumerate(A[n]):
            if not (i%3 and i//3%3):
                continue
            m,j,tau = data(row)
            if row[1]==2*m and 3*j==7*m and not (i//9%3 and not i//27%3):
                pairs = [(3-tau,3-tau,'continue')]
            elif 2*row[1]>=5*m:
                pairs = [(a,3-a,'start') for a in [1,2]]
            else:
                continue
            for a,b,kind in pairs:
                old = delay(A,n,i,a,3-b)
                c = (tau-a)%3
                new = delay(A,n+2,9*i+3*a+b,3-c,c)
                assert 0<old<3*m and new>0
                if old<2*m:
                    assert new==3*old, (n,i,a,old,new,m)
                    counts[kind,'short']+=1
                elif i//9%3:
                    assert new==4*m+old, (n,i,a,old,new,m)
                    counts[kind,'long']+=1
                else:
                    counts[kind,'two units long']+=1
    print('actual comparisons',sorted(counts.items()))


if __name__=='__main__':
    if not __debug__ or len(sys.argv)!=2:
        raise SystemExit('Supply atlas directory with assertions enabled')
    compare(load(Path(sys.argv[1]),13))
