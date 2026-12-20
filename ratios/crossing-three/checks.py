from fractions import Fraction as Q
from math import gcd
R={}
def add(w,d,e):
    assert R.setdefault(w,(d,e))==(d,e)
def reset(w,d,e):
    assert e>2*d
    add(w,d,e)
    for a in '12':
        add(w+a,2*d,3*d)
    add(w+'11',3*d,6*d)
    add(w+'0',d,3*d)
for w,m,n in [('12',4,6),('1212011',54,84),('11011',18,30),('1101',10,18),('121201',28,54),('102111011',108,192),('101222011',108,198)]:
    add(w,m,n)
    add(w+'0111',6*m,9*n)
    for i in range(1,6 if m==4 else (4 if m<=18 else 3)):
        M=2**i*m
        t=8*(M-m)+3*n
        z=w+'0'+'10'*i
        add(z+'221',6*M,3*t)
        add(z+'111',6*M,18*M)
for z,d,e in [('1212010111',168,486),('12010111',48,144),('12010221',48,150)]:
    reset(z,d,e)
add('1021110110101101011',11664,17280)
add('120101010101101011',3456,5976)
with open('cases.txt','w') as f:
    for w,(d,e) in sorted(R.items(),key=lambda v:max(v[1])):print(w,d,e,file=f)
print(len(R))
