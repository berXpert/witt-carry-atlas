"""Match every retained prefix against one directly measured delayed word."""
from collections import Counter
from fractions import Fraction
from pathlib import Path
import sys

sys.path.insert(0, 'research/chapter16/census13')
from flags import word


def main(extra, direct):
    seen = set()
    counts = Counter()
    peak = {}
    for source, observation in zip(extra,direct,strict=True):
        index,m,a,b,c = map(int,source.split())
        w,k,d,sign = observation.split()
        k = int(k)
        assert m==int(d) and int(sign) in (1,2) and 8*m<=k<9*m
        assert w==word(14,index)+str(a)+str(b)+str(c) and w not in seen
        seen.add(w)
        kind = 'half' if a==b else 'third'
        counts[kind,k>8*m] += 1
        ratio = Fraction(k,m)
        if kind not in peak or ratio>peak[kind][0]:
            peak[kind]=(ratio,w,k,m)
    assert len(seen)==4080
    print('direct delayed words',len(seen))
    for kind in sorted(peak):
        print(kind,'at 8m',counts[kind,False],'above 8m',counts[kind,True],
              'peak',*peak[kind])


if __name__=='__main__':
    if not __debug__ or len(sys.argv)!=3:
        raise SystemExit('Use python3 -B summary.py EXTRA DIRECT with assertions')
    with Path(sys.argv[1]).open() as extra, Path(sys.argv[2]).open() as direct:
        main(extra,direct)
