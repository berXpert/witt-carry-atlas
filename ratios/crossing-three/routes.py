"""Construct all three words using the carry lemmas in the notes."""
from fractions import Fraction as Q
from pathlib import Path
import csv

def seeds():
    for part in Path('seeds.txt').read_text().split('seed ')[1:]:
        word,*rows,last=part.splitlines()
        trace=[tuple(map(int,row.split())) for row in rows]
        m=trace[-1][1]
        n=int(last.split()[1])
        assert [r[0] for r in trace]==list(range(len(word)+1))
        assert all(r[2] in [1,2] for r in trace)
        if word=='12':
            assert (m,n)==(4,6)
        else:
            assert 5*m<=3*n<6*m
            for i,lead,source,end in [(0,m,2,n-2*m//3),(1,n,7,n),(2,3*m,2,3*n-2*m),(4,9*m,2,4*m+3*n)]:
                # Initial row, then all the corrections, with the empty prefix at digit 0.
                def g(a,b):
                    return 3**a if b=='0' else (2 if a%2==0 else 4)*3**(a//2)
                costs=[(min(3**(i+len(word)),g(i+len(word),'1')),-1)]
                costs.extend((g(i+len(word)-1-l,b)*trace[l][1],l) for l,b in enumerate(word))
                first,second=sorted(costs)[:2]
                print(word,'row',i,'lowest two costs',first,second)
                assert first==(lead,source) and second[0]>end
                if i!=1:
                    assert (i+len(word)-1-source)%2==0 and 4*end<=5*lead
        yield word,(m,n)

def advance(label,m,n):
    assert Q(4,3)<Q(n,m)<2
    if label=='A':
        assert 3*n>=5*m
        return '0111',6*m,9*n
    name,k=label[0],int(label[1:])
    assert k>=1
    M=2**k*m
    t=8*(M-m)+3*n
    assert 6*M<t<8*M
    suffix='0'+'10'*k
    if name=='G': assert 4*t>27*M
    end,d,e={'F':('1101011',54*M,12*t),'G':('110101',4*t,54*M),
             'E':('1222011',54*M,6*(10*M+t)),'N':('221',6*M,3*t)}[name]
    return suffix+end,d,e

starts=dict(seeds())
with open('witnesses.csv','w',newline='') as f:
    log=csv.writer(f)
    log.writerow(['target','block','digits_added','length','interior','d','e','ratio'])
    for i,(w,path) in enumerate([('102111011','F1 G2 A'),('101222011','F7 F2 F2 N1'),('12','F4 E5 F2 F2 N2')]):
        goal=Q(729,256)*Q(9,8)**i
        m,n=starts[w]
        for label in ['seed']+path.split():
            if label=='seed':
                extra=w
            else:
                extra,m,n=advance(label,m,n)
                w+=extra
            log.writerow([goal,label,extra,len(w),w,m,n,Q(n,m)])
            print(label,len(w),m,n,Q(n,m))
        assert Q(n,m)==goal
        print(w,float(goal))
