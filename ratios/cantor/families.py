"""Exact examples from the two block laws proved in the accompanying note."""
import csv
from fractions import Fraction as F
from math import isqrt
from blocks import A,B,C,S,T,seed5,seed17

x,y=F(80,51),F(8,5)
def s(q): return (8+q)/6
def t(q): return F(40,27)+q/18
assert x==t(x)<t(y)<s(x)<s(y)==y

def prefix_c(d,e):
    assert F(7,5)<=F(e,d)<=F(64,45) or x<=F(e,d)<=y
    return 96*d+12*e,216*d

def apply(pair,block):
    d,e=pair
    q=F(e,d)
    assert x<=q<=y
    if block==T:
        d,e=16*d+6*e,36*d
        assert F(7,5)<=F(e,d)<=F(64,45)
        d,e=3*e,6*d
    else:
        assert block==S
    d,e=prefix_c(d,e)
    assert F(3*d,e)==(t(q) if block==T else s(q))
    return e,3*d

def row(label,k,word,pair):
    d,e=pair
    assert word.endswith('1') and e%3==0
    return [label,k,len(word)-1,word[:-1],e//3,d,str(F(3*d,e)),str(F(e,d)),len(word),word]

u,v=prefix_c(22032,31104)
assert (u,v)==(2488320,4758912) and F(3*u,v)==x
initial=(v,3*u)
word=seed17+S
assert len(word)==33
with open('families.csv','w',newline='') as out:
    writer=csv.writer(out)
    writer.writerow(['sequence','index','length_large','word_large','d_large','e_large','large_ratio','small_ratio','length_small','word_small'])
    for n in range(13):
        d,e=apply(initial,T)
        p=F(e,d)
        assert p==F(212,135)-F(4,2295*6**n)
        writer.writerow(row('approach',n,word+T,(d,e)))
        if n<=5:print(n,p,3/p,f'{float(3/p):.12f}')
        word+=S
        initial=apply(initial,S)
    pair=(270,432)
    word=seed5
    for k in range(1,13):
        pair=apply(pair,T)
        word+=T
        d,e=pair
        assert F(e,d)==x+F(8,255*18**k)
        assert F(3*d,e)==F(765*18**k,8*(50*18**k+1))
        if k==1:
            assert (e//3,d,e)==(3297024,6298560,9891072)
            assert word[:-1]=='102011001101010110101101010110101'
        if k<=2:
            prime=(53,953)[k-1]
            assert (50*18**k+1)==17*prime
            assert not any(prime%v==0 for v in range(2,isqrt(prime)+1))
            assert F(3*d,e).denominator%prime==0
        writer.writerow(row('exact',k,word,pair))
        if k<=3: print(k,word[:-1],F(3*d,e))
print('All example checks passed.')
