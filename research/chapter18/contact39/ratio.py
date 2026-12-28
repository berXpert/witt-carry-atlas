"""Joint derivative ratio head where the two stripped orders coincide."""
from collections import Counter,defaultdict
from itertools import product
import sys

D=defaultdict(dict)
totals=Counter()
with open(sys.argv[1],'rb') as data,open(sys.argv[2],'rb') as parents:
    for n in range(320):
        for u in product((1,2),repeat=5):
            for digits in product((1,2),repeat=5):
                b,a,c,p,q=digits
                s=(b-a-p)%3
                if not s:continue
                x,y,k,h,aligned,r,v,t=data.read(8)
                H=parents.read(324)
                k+=100
                assert x==3-b and y==s and H[k]==h and H[0]==t
                if not aligned:
                    totals['unaligned']+=1
                    continue
                totals['visible' if r else 'clipped']+=1
                key=x,y,2268+k,h,1620+r if r else None,v
                if t not in D[key]:
                    D[key][t]='0'*n+''.join(map(str,u))+'0'+''.join(map(str,digits))
    assert not data.read() and not parents.read()
print(totals)
print(Counter(map(len,D.values())))
print(next((k,d) for k,d in D.items() if k[-1] and len(d)>1))
