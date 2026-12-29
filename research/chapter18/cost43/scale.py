"""Independent arithmetic and lower-envelope tests. No path enumeration."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations,product
def intersections(forms):
    hits=set()
    for (p,a),(q,b) in combinations(forms,2):
        t=Q(b-a,p-q)
        if p*t+a==min(m*t+c for m,c in forms):hits.add(t)
    return sorted(hits)
assert intersections([(9,-2916),(3,2916)])==[972]
assert intersections([(27,-6318),(3,-486),(1,162)])==[243,324]
assert intersections([(81,-6480),(27,-2106),(3,-162),(1,54)])==[81,108]
assert intersections([(3,-1458),(9,-5832),(1,486)])==[729,972]

# A common F power is removed from the next row. Only its first
# two coefficients matter for the order increase of a pullback.
for p,w,x,y,a,b in product((1,2),range(3),*([range(3)]*4)):
    if x==y==0:continue
    A,B=p*(1+w)*x,w*x
    C,D=x+p*(1+w)*a+p*y,w*a+y
    rise=int(A%3==B%3==0)
    assert rise==int(x==0)
    if rise:assert C%3 or D%3

def record(path):
    return [list(map(int,line.split())) for line in Path(path).read_text().splitlines()
            if not line.startswith('count')]

for r in (20,21,22):
    N=11286*3**r+4
    T=3**(r-3)
    M=3**r
    order=2*3**(r+7)
    assert N==418*(81*3**r)//3+4
    assert N+1-30*3**(r+5)<17*3**(r+5)-1
    net=N-2*order-8*3**(r+5)
    assert net==16038*T+4==4374*T+4*(2916*T+1)
    prev=11286*3**(r-1)+4
    assert prev-14*3**(r+5)==9720*T+4<10935*T-1
    assert 4374*T+3240*T+4+3*(2808*T-1)<net
    assert 1458*T+1080*T+4<2808*T
    assert max(3*(117*T+4),9*(39*T+4))<486*T
    assert 972*T+360*T+4<1350*T
    w=972*T+1
    bound=min(9*w-2916*T,2916*T+3*w)+1080*T+4
    assert bound<=6912*T+13<min(net-8748*T,7047*T-1)
    assert 8748*T+6912*T+13<5227*M//9<net
    assert 12960*T+2*(4*M)<net
    assert 972*T+972*T+3**(r-8)+360*T+4<4374*T+4
    assert max(39*T+4,3*(13*T+4),39*T+36)<54*T
    assert 66*T+12<72*T<81*T-3**(r-15)
    delta=3**(r-6)
    assert 6*T+(3*T+delta)//3<8*T and 9*delta<M
    rows=[]
    for d in range(r-6):
        B=2*3**(r-1-d)
        first=40*(B//54)+4
        second=45*(B//54)-1
        assert first<second<B
        if d:assert 3*B+first<min(3*B+rows[-1][2],6*B)
        rows.append([d,B,first,second,B//2])
    assert 3*rows[0][1]+rows[0][2]<4*M
    print('units',15+2*r,'order',order,'alternating',N,'net',net,'last',rows[-1])
    if r==22:continue
    txt=Path('../cost38/ledger.txt').read_text().splitlines()
    pos=next(i for i,line in enumerate(txt) if line.startswith(str(r)+' '))
    assert [list(map(int,line.split())) for line in txt[pos+1:pos+1+len(rows)]]==rows
    hist=record('../cost38/'+('control' if r==20 else 'minus')+'.txt')
    for d,k,guard,last,num in hist:
        assert 2*k<rows[d][-1] and last<=r-7
    hits=record('../cost36/middle.txt' if r==20 else '../cost38/minus-scan.txt')
    for d,k,t,count in hits:assert t==-1 or 0<=t<rows[d][-1]
    total=sum(t[-1] for t in hist)
    assert sum(t[-1] for t in hits)==404*total
    plus=record('../cost36/plus.txt' if r==20 else '../cost38/plus-scan.txt')
    assert all(0<t[2]<=delta for t in plus)
    print('paths',total,'latest plus',max(t[2] for t in plus),'cap',delta)
