"""Small independent ghost-test inputs. Assertions enabled."""
from fractions import Fraction as Q
rows={}
def add(w,m,n):
    assert rows.setdefault(w,(m,n))==(m,n)
for w,m,n in [('1',2,4),('12',4,6),('121',6,12),('12011',18,24),('11',5,6),('1101',10,18),('1212011',54,84),('101222011',108,198)]:
    add(w,m,n)
    for t in range(2,10):
        if 3*n==5*m:continue
        add(w+'0'*t,m,min(3*n,5*m)+2*(t-2)*m)
    if 3*n>=4*m and n!=2*m:
        add(w+'011',3*n,6*m)
        if 3*n>4*m:add(w+'0111',6*m,9*n)
for w,m,n in [('121',6,12),('12',4,6)]:
    for k in range(1,5):
        M=m*2**k
        t=8*(M-m)+3*n
        z=w+'0'+'10'*k
        add(z+'110',t,18*M)
        for suffix,d,e in [('1101011',54*M,12*t),('110101',4*t,54*M),('1222011',54*M,6*(10*M+t)),('122201',2*(10*M+t),54*M)]:
            if suffix=='110101' and 4*t<=27*M: continue
            add(z+suffix,d,e)
            if k==1 and max(3*e,5*d)<4800 and 3*e!=5*d:
                add(z+suffix+'00',d,min(3*e,5*d))
for w,m,n in [('10',2,6),('1011',12,12),('120110',18,54),('1201101',36,76),('12011001',36,72),('120110001',36,72),('1101100',18,96),('121010110101100',648,3024)]:
    add(w,m,n)
with open('cases.txt','w') as f:
    for w,(m,n) in sorted(rows.items(),key=lambda a:max(a[1])):print(w,m,n,file=f)
print(len(rows))
