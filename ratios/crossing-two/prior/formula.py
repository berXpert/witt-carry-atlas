"""Apply proven block formulas. These are not direct polynomial expansions."""
from fractions import Fraction as F
import csv
A,B,C='0101101','011','01010110101'
def chain(x,y):
    assert F(125,72)<=F(y,x)<=F(16,9)
    x,y=16*x+6*y,36*x
    assert F(4,3)<F(y,x)<F(3,2)
    x,y=3*y,6*x
    assert F(29,20)<=F(y,x)<F(3,2)
    return 96*x+12*y,216*x
exact='102111011'+A+B+C
d,e=chain(108,192)
assert len(exact)==30 and (d,e)==(1327104,2519424) and F(e,d)==F(243,128)
print(exact,d,e,F(e,d))
with open('ratios.csv','w') as out:
    w=csv.writer(out)
    w.writerow(['k','word','d','e','e/d','partner','distance','128e-243d'])
    w.writerow(['exact',exact,d,e,'243/128','128/81','0',0])
    for k in range(4,21):
        m=1<<k
        word='10'*k+'1101011'+A+B+C
        d,e=chain(54*m,96*m-36)
        assert F(e,d)==F(243*m,128*m-3)
        assert F(3*d,e)==F(128,81)-F(1,27*m)
        w.writerow([k,word,d,e,F(e,d),F(3*d,e),F(e,d)-F(243,128),128*e-243*d])
