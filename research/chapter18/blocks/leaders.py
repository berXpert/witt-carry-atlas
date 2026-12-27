"""Check all champions via the fixed six-pair formula, independently of the adaptive cutoff choice."""
from concurrent.futures import ProcessPoolExecutor
import sys
from predict import project,quiet,slots
def check(w):
    j=len(w)//2
    assert quiet(*slots(w))
    poly=project(w)[2]
    assert min(poly)==51*3**(j-6) and poly[min(poly)]==1
    return w
if __name__=='__main__':
    assert len(sys.argv)==2 and __debug__
    rows=[w for j in range(11,15) for w,r,c in map(str.split,open('quiet%d.txt'%j)) if int(r)>=51*3**(j-6)]
    with ProcessPoolExecutor(6) as pool:
        print('leaders checked',len(list(pool.map(check,rows))))
