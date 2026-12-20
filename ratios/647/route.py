"""Backward search and exact order computation. Python 3.9+."""
from fractions import Fraction as Q
from heapq import heappop,heappush
from math import gcd
import csv
seed='110110101101011'
X,Y=Q(4,3),Q(2)
targets=[Q(3104,1941),Q(920,647),Q(1016,647),Q(1032,647)]
def law(label):
    name=label[0]
    k=int(label[1:])
    assert name in 'FGDE' and k>=1
    return name,k,'0'+'10'*k+('122201' if name in 'DE' else '110101')+('1' if name in 'FE' else '')
def step(state,label):
    w,d,e=state
    assert X<Q(e,d)<Y
    name,k,suffix=law(label)
    M=2**k*d
    t=8*(M-d)+3*e
    assert 6*M<t<8*M
    if name=='G': assert 4*t>27*M
    l=10*M+t
    D,E={'F':(54*M,12*t),'G':(4*t,54*M),'D':(2*l,54*M),'E':(54*M,6*l)}[name]
    assert X<Q(E,D)<Y
    return w+suffix,D,E
def search(target,kmax=4,budget=60):
    # Shortest suffix in this bounded alphabet from the given seed.
    start=Q(13,9)
    todo=[(0,target,())]
    seen=set()
    while todo:
        n,y,path=heappop(todo)
        if y in seen:continue
        if n>budget:break
        seen.add(y)
        if y==start:return path
        for k in range(1,kmax+1):
            for name in 'FGDE':
                z=3/y if name in 'GD' else y
                if name in 'FG':x=Q(8,3)+3*2**(k-1)*(z-Q(16,9))
                else:x=Q(8,3)+3*2**k*(z-2)
                label=name+str(k)
                if X<x<Y and x not in seen:
                    heappush(todo,(n+len(law(label)[2]),x,(label,)+path))
    return None
def check_seed():
    lines=open('seed.txt').read().splitlines()
    ds=[]
    for index,s in enumerate(lines[:-1]):
        j,d,c=map(int,s.split())
        assert j==index and d>=1 and c in [1,2]
        ds.append(d)
    assert len(ds)==len(seed)+1 and ds[-1]==1944 and lines[-1]=='change 2808'
    def cost(b,i):
        return 3**i if b=='0' else (2 if i%2==0 else 4)*3**(i//2)
    for i in [1,2]:
        t=[(cost(c,i+len(seed)-1-j)*ds[j],j) for j,c in enumerate(seed)]
        t.extend([(cost(c,i+len(seed)),-1) for c in '01'])
        t.sort()
        print('seed row',i,t[:3])
        if i==1:
            assert t[0][0]==2808<t[1][0] and t[0][1]>=0 and seed[t[0][1]]=='1'
        else:assert t[0][0]>=min(3*1944,2*2808)
    return seed,1944,2808
if __name__=='__main__':
    state=check_seed()
    path=search(targets[0])
    print('entry path',path)
    assert path==('D1','F4','E2','D1')
    with open('witnesses-647.csv','w',newline='') as out:
        writer=csv.writer(out)
        writer.writerow(['block','digits_appended','length','d','e','ratio','common_scale','interior_low_to_high'])
        for i,label in enumerate(('seed',)+path+('F1','F2','F2','F2')):
            if i:state=step(state,label)
            w,d,e=state
            r=Q(e,d)
            if i>=4:assert r==targets[(i-4)%4]
            print(label,len(w),d,e,r,gcd(d,e))
            writer.writerow([label,law(label)[2] if i else seed,len(w),d,e,r,gcd(d,e),w])
            if i in (6,7):
                print(w)
                assert 647*e==(1016 if i==6 else 1032)*d
    with open('cases.txt','w') as file:
        for base in [('12',4,6),('1212011',54,84)]:
            for label in ['D1','E1','D2','E2','D3','E3']:
                print(*step(base,label),file=file)
        print(*step(('12',4,6),'F4'),file=file)
        print(*step(('12',4,6),'F1'),file=file)
    with open('extra-cases.txt','w') as file:
        for base in [('1101',10,18),('121201',28,54)]:
            for label in ['D1','E2']: print(*step(base,label),file=file)
        print(*step((seed,1944,2808),'D1'),file=file)
