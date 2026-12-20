"""Exact arithmetic using the carry laws, not independent ghost computations."""
import csv
from fractions import Fraction as Q
A,B,C='0101101','011','01010110101'
def follow(d,e,old=False):
    d,e=e,3*d
    p=Q(e,d)
    if old:
        assert Q(125,72)<=p<=Q(16,9)
    else:
        assert Q(14,9)<=p<=Q(8,5)
    d,e=16*d+6*e,36*d
    assert Q(4,3)<Q(e,d)<Q(3,2)
    cross=Q(3*e,2*d)
    d,e=3*e,6*d
    assert cross==Q(3*d,e)>2
    if old: assert Q(29,20)<=Q(e,d)<Q(3,2)
    else: assert Q(38,27)<=Q(e,d)<=Q(64,45)
    return 96*d+12*e,216*d,cross
d,e=64,108
word='10211101'
with open('hierarchy.csv','w') as out:
    rows=csv.writer(out)
    rows.writerow(['n','length','word','d','e','r','partner','crossing_by_replacing_C_with_1'])
    for n in range(13):
        r=Q(e,d)
        assert 3/r==Q(80,51)+Q(32,153)/18**n
        D,E,branch=follow(d,e,n==0)
        assert Q(E,D)==162*r/(80*r+9)
        assert branch==27*r/(8*r+9)
        rows.writerow([n,len(word),word,d,e,r,3/r,branch])
        if n<6: print(n,len(word),d,e,r,3/r,branch)
        word+='1'+A+B+C
        d,e=D,E
for k in range(4,41):
    d,e=32*2**k-12,54*2**k
    for n in range(15):
        p=Q(3*d,e)
        assert p==Q(80,51)+(Q(32,153)-Q(2,3*2**k))/18**n
        d,e,_=follow(d,e,n==0)
print('All recurrence checks passed.')
