from atlas import *
from pathlib import Path
from math import prod
import re
a,P,U,Z,w=get(243)
best={}
def save(d,s):
    if d<=287 and (d not in best or len(s)<len(best[d])):best[d]=s
for (d,e),s in P.items():
    if d<=243:save(d,s)
assert len(best)==123
for filename in ('seven/spectrum.csv','tail/spectrum.csv','weight192.csv'):
    for row in csv.DictReader(open(filename)):
        save(int(row['order']),row['interior'])
for f in Path('w216').glob('result*'):
    for row in f.read_text().splitlines()[1:]:
        d,s=row.split();save(int(d),s)
save(256,'101010101010101')
with open('first-orders.csv','w',newline='') as f:
    out=csv.writer(f)
    out.writerow(['d','ternary','attainable','interior'])
    for d in range(1,288):
        n=d;t=''
        while n:n,c=divmod(n,3);t=str(c)+t
        out.writerow([d,t,'yes' if d in best else 'no',best.get(d,'')])
print('present',len(best),'missing',287-len(best))
print('gaps after 243',[i for i in range(244,288)if i not in best])
print('present after 243',[i for i in range(244,288)if i in best])
for row in csv.DictReader(open('tail/proof/orders.csv')):
    assert (int(row['order']) in best)==(row['status']=='present')
