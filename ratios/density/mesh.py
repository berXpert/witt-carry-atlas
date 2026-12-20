"""Exact mesh measurements. Python 3.10+ standard library."""
from maps import *
import csv
from bisect import bisect_left,bisect_right
from collections import defaultdict
from itertools import pairwise
from heapq import merge
from decimal import Decimal,getcontext
getcontext().prec=30
def dec(p):return Decimal(p.numerator)/Decimal(p.denominator)
I=(Q(80,51),Q(8,5))
windows={'D':(X,Y),'original':I,'left':(Q(212,135),Q(232,147)),'right':(Q(1852,1173),Q(244,153))}
# Monotone branch images of sorted lists. Deduplicate by exact ratio.
def advance(ratios):
    streams=[ratios]+[[value(name,p) for p in ratios if name!='G1' or p>Q(11,6)][::(1 if name[0]=='F' else -1)] for name in blocks]
    out=[]
    for p in merge(*streams):
        if not out or p!=out[-1]: out.append(p)
    return out
def stats(ratios,a,b):
    begin,end=bisect_right(ratios,a),bisect_left(ratios,b)
    h,l,r=max((r-l,l,r) for l,r in pairwise([a]+ratios[begin:end]+[b]))
    return end-begin,h,l,r
if __name__=='__main__':
    ratios=[Q(3,2)]
    with open('mesh.csv','w',newline='') as out:
        wr=csv.writer(out)
        wr.writerow(['blocks_at_most','window','strictly_inside','width','left','right','fraction_of_window'])
        for i in range(8):
            if i:ratios=advance(ratios)
            print(i,len(ratios),flush=True)
            for label,(a,b) in windows.items():
                num,h,l,r=stats(ratios,a,b)
                wr.writerow([i,label,num,h,l,r,str(dec(h/(b-a)))])
                if label=='D' and i>=3:assert h<=Q(2297,3528)*prev
                if label=='D':prev=h
                print(label,num,'gap',f'{float(h):.10g}', f'{float(100*h/(b-a)):.6f}%',l,r,flush=True)
