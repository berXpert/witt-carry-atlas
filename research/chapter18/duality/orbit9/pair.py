from inputs import *
from child import normalize, cube, mul
from exact import reduce
def measure(line):
 z,w,C,G=parse(line)
 a,b=extend(C,G,243,w[-2:],1458)
 y=(G-int(w[-2])*mul(C,C,972))%3
 b=cube(y,1944)
 b[972:]=(b[972:]+int(w[-1])*mul(b,y,972))%3
 b[::3]=a[::3]=0
 v=normalize(a[782:],b[1268:],2240,4184)
 return trits(v)
def canon(v):
 return trits(reduce(np.frombuffer(v,dtype=np.uint8).astype(np.int32),2240,4184)[0])
