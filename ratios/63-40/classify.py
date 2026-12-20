"""Exact orbit and closure tests for A, P=AB and S."""
from fractions import Fraction as Q
from collections import deque,Counter
from math import gcd
import csv
X,Y=Q(4,3),Q(8,5)
I=Q(80,51)
def parents(y):
    for t,x in (('A',6/y-Q(8,3)),('P',3*y-Q(8,3)),('S',6*y-8)):
        if X<=x<=Y: yield t,x
def classify(y,seeds,cap=1000):
    seen=set()
    queue=deque([(y,'')])
    children={}
    while queue:
        x,path=queue.popleft()
        if x in seen: continue
        if x in seeds:return 'exact',x,path,len(seen)
        if len(seen)>=cap:return 'unresolved',None,'',len(seen)
        seen.add(x)
        children[x]=list(parents(x))
        for t,z in children[x]: queue.append((z,t+path))
    live=set(seen)
    while True:
        new={x for x in live if any(z in live for _,z in children[x])}
        if new==live:break
        live=new
    return ('limit only' if live else 'outside closure'),None,'',len(seen)

from carry import getseeds,apply
def census(n=1000):
    seeds=getseeds()
    levels=[{Y},{Y,Q(3,2)},{Y,Q(3,2),Q(14,9)},set(seeds)-{Q(161,108),Q(216,161)},set(seeds)]
    counts=[Counter() for _ in levels]
    with open('census.csv','w',newline='') as out:
        writer=csv.writer(out)
        writer.writerow(['ratio','denominator','seed_8_5','two_seeds','three_seeds','five_seeds','seven_seeds','source','path','interior','length','d','e','visited_final'])
        for b in range(1,n+1):
            for a in range((80*b+50)//51,8*b//5+1):
                if gcd(a,b)>1: continue
                y=Q(a,b)
                answers=[classify(y,group) for group in levels]
                for counter,answer in zip(counts,answers):
                    assert answer[0]!='unresolved'
                    counter[answer[0]]+=1
                status,source,path,visited=answers[-1]
                details=['']*6
                if status=='exact':
                    w,d,e=apply(seeds[source],path)
                    assert Q(e,d)==y
                    details=[source,path,w,len(w),d,e]
                if status=='limit only':print('Limit only within the final system',y)
                writer.writerow([y,b]+[v[0] for v in answers]+details+[visited])
            if b in (40,100,500,1000):
                for group,count in zip(levels,counts):
                    print('denominator through',b,'seeds',len(group),'total',sum(count.values()),dict(count))
                if b==500: assert counts[-1]==Counter({'exact':71,'outside closure':2320})
    assert classify(Q(63,40),{Y})[:3]==('exact',Y,'ASPAAS')

if __name__=='__main__':
    import sys
    if len(sys.argv)==1:census()
    else:
        r=Q(sys.argv[1])
        if not X<=r<=Y:raise ValueError('Use a target in [4/3,8/5]')
        seeds=getseeds()
        status,source,path,visited=classify(r,seeds)
        print('Within the seven specified seeds and three blocks only',status,source,path,visited)
        if status=='exact': print(*apply(seeds[source],path))
