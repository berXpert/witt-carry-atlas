"""Direct signed controls and finite field calculations."""
import sys
from itertools import product
from pathlib import Path
sys.path.insert(0,'../mid41')
from interval import matrix,primitives

def mul(f,D):
    a,b=f
    u,v,w,z=D
    return (a*u+b*w)%3,(a*v+b*z)%3

def plus(a,b):
    return tuple((x+y)%3 for x,y in zip(a,b))

def projective(M):
    # Divide by top left, a unit with constant one.
    R=[]
    for i,row in enumerate(M):
        R.append(tuple((x-sum(M[j][0]*R[i-j][u] for j in range(1,i+1)))%3
                       for u,x in enumerate(row)))
    return tuple(R)

for n in range(1,7):
    words=[''.join(primitives[c,1] for c in t) for t in product('HK',repeat=n)]
    assert len({projective(matrix(w,2*len(w))) for w in words})==2**n
    print('blocks',n,'projective',len(words))

rows=list(product(range(3),repeat=2))
ms=list(product(range(3),repeat=4))
count=needed=0
for D,E,f,g in product(ms[1:],ms,rows[1:],rows):
    count+=1
    if mul(f,D)!=(0,0):continue
    if plus(mul(f,E),mul(g,D))!=(0,0):continue
    needed+=1
    assert mul((f[1],-f[0]),D)!=(0,0)
print('separator cases',count,'needed',needed)
for line in Path('../synthetic2/trits40.txt').read_text().splitlines():
    sign,m,N,total,code,a,b,c,*_=line.split()
    if (m,N)!=('2','11'):continue
    a,b,c=map(int,(a,b,c))
    assert code=='0200' and a+b+c==int(total)
    print('sign',sign,'surviving squared bias numerator',a*a+b*b+c*c-a*b-b*c-a*c,
          'denominator',int(total)**2,'uniform',0)
