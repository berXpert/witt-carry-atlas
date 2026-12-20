from fractions import Fraction as Q
from itertools import product
tests={}
def test(w,d,e):
    assert tests.setdefault(w,(d,e))==(d,e)
for word,d,e in [('1',2,4),('11',5,6),('12',4,6),('120',4,12),('1201',8,16),('12011',18,24),('12012',16,24),('120121',24,48),('120111',24,54),('1201111',48,72),('1201112',48,72),('12011111',72,144)]:
    test(word,d,e)
for i in range(1,5):
    test('1'+'20111'*i,24*12**(i-1),54*12**(i-1))
for a,b,c in product('12',repeat=3):
    test('120111'+a+'0'+b+b+c,288,648)
for w,d,e in [('12',4,6),('1212011',54,84),('11011',18,30),('10211101',64,108),('1101',10,18)]:
    test(w,d,e)
    test(w+'0111',6*d,9*e)
for k in range(1,4):
    w='12'+'0'+'10'*k+'1222011'
    m=4*2**k
    l=18*m-14
    test(w,54*m,6*l)
    test(w+'20111',36*l,27*54*m)
    assert Q(27*54*m,36*l)==Q(9,2)/Q(6*l,54*m)
with open('cases.txt','w') as out:
    for w,(d,e) in sorted(tests.items(), key=lambda kv:max(kv[1])):
        print(w,d,e,file=out)
print(len(tests),'test cases')
