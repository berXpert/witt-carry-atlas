"""Predict the 7/3 records at length 16 from direct checks on shorter words."""
from collections import Counter
from pathlib import Path
import sys
from trace import load, data
sys.path.insert(0,'exploration')
from two_units import first, ghosts


def recover(A,observations,exe):
    freq = Counter()
    saved = {}
    for row in observations:
        w,k,m,sign = row.split()
        if w[-3]==w[-2]:
            continue
        k,m = int(k),int(m)
        assert len(w)==17 and 8*m<=k<9*m
        count = 0
        while True:
            i,b,q,r,s = map(int,w[-5:])
            assert q==s==3-r and b==r
            z = w[:-5]
            v = int(z,3)
            d,j,tau = data(A[len(z)][v])
            assert d*3==m and tau==(b+i)%3 and v%3 and v//3%3 and v//9%3
            count += 1
            w = z+str(i)+str(3-b)+str(b)
            m = d
            if i!=b:
                assert 2*A[len(z)][v][1]>=5*m
                break
            assert 3*j==7*m and v//27%3
        if w not in saved:
            (p,), = ghosts(exe,[(w,9*m-1,1)])
            saved[w] = first(p)[0]
        old = saved[w]
        assert 8*m<=old<9*m
        # Each insertion preserves the integer excess over eight.
        assert k-8*m*3**count == old-8*m
        freq[len(z.split('0')[-1]),count] += 1
    print('shorter controls',len(saved),'predictions',sum(freq.values()),sorted(freq.items()))


if __name__=='__main__':
    if not __debug__ or len(sys.argv)!=4:
        raise SystemExit('Supply atlas directory, direct observations and ghost executable')
    recover(load(Path(sys.argv[1]),13),Path(sys.argv[2]).read_text().splitlines(),sys.argv[3])
