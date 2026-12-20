"""Generate an exact list of exits for the cycles surviving a first swap."""
from fractions import Fraction as Q
import csv

def bounds(w):
    a,b=Q(4),Q(28,5)
    for c in reversed(w):
        if c=='E': a,b=(a+28)/6,(b+28)/6
        else: a,b=(a+8)/3,(b+8)/3
    return a,b

def find(w):
    a,b=bounds(w)
    A,B=27,0
    path=[]
    for _ in range(22):
        lo,hi=sorted((A/a+B,A/b+B))
        if lo>Q(9,2) and hi<6:
            for d in (32,64):
                if (A+4*B)%d==0 and 8*B%d==0 and max(A+B*a,A+B*b)<d:
                    return w,' '.join(path),A,B,d
        if lo>Q(16,3):c=18
        elif hi<Q(16,3):c=16
        else:return
        low,high=c-3*hi,c-3*lo
        if low<=0:return
        h=0
        while (1<<h)*low<2:h+=1
        t=1<<h
        if t*high>=4:return
        A,B=3*t*A,8-t*c+3*t*B
        path.append(('F'+str(h+1)) if c==16 else ('E'+str(h)))

def build():
    rows=[]
    todo=['E']
    for _ in range(15):
        remainder=[]
        for w in todo:
            for c in 'EF':
                v=w+c
                if any(p in v for p,*_ in rows): continue
                found=find(v)
                if found:rows.append(found)
                else:remainder.append(v)
        todo=remainder
    assert not todo
    with open('exits.csv','w',newline='') as f:
        out=csv.writer(f)
        out.writerow(['pattern','inverse_steps_between_swaps','A','B','divisor'])
        out.writerows(rows)
    print(len(rows),'exit patterns')
if __name__=='__main__':build()
