from pathlib import Path
import sys
sys.path[:0]=[str(Path(__file__).resolve().parents[1]/x) for x in ('orbit5','review7')]
if not __debug__:
    raise RuntimeError('assertions required')
from child import parse,extend,np,trits,q12,q256
def row(line):
 z,w,A,B=parse(line)
 a,b=extend(A,B,243,w[-2:],1458)
 e=(a[0]*b-np.convolve(a,a)[:1458])%3
 e[::3]=0
 return e
