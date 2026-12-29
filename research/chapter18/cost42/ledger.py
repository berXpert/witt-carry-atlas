"""Check the scale change and account for the complete pending-set chain."""
from pathlib import Path
from collections import Counter
def lines(name):
    return [r.split() for r in Path(name).read_text().splitlines()]
for r in (20,21):
    T=3**(r-3)
    N=304722*T+4
    assert N==418*3**(r+3)+4
    assert N+1-30*6561*T<17*6561*T-1
    assert N-236196*T-52488*T==16038*T+4
    assert (N-4)//3+4-65610*T-26244*T==9720*T+4<10935*T-1
    assert 4374*T+4*(2916*T+1)==16038*T+4
    assert 4374*T+3240*T+4+3*(2808*T-1)<16038*T+4
    assert 1458*T+1080*T+4<2808*T
    assert max(3*(117*T+4),9*(39*T+4))<486*T
    assert 972*T+360*T+4<1350*T
    assert 8748*T+6912*T+13<3*T*5227<16038*T
    assert 6912*T+13<min(7290*T+4,7047*T-1)
    assert 12960*T+216*T<16038*T
    assert 3*(40*T+4-27*T)<54*T
    assert 66*T+12<72*T
    assert 39*T+36<54*T
    assert 3*(3*T+3**(r-6))<18*T
    assert 6*T+(3*T+3**(r-6))//3<8*T
    print(r,T,N,16038*T+4)
# Exact witness words. The delay theorem, not a direct large ghost
# computation, supplies the orders for each initial zero count.
for e in '12':
    w='2111'+e+'21'+'2211'*10+'22'+'121'
    for j in '12':
        for k in '12':
            v=w+j+4*k
            assert len(v)==57
            print(v,v[:-1]+str(3-int(k)))
M=3**21
for d,k,guard,last,num in lines('../cost38/minus.txt'):
    assert 2*int(k)<M//3**(int(d)+1)
for d,k,h,num in (x for x in lines('../cost38/plus-scan.txt') if len(x)==4):
    if d!='count':assert 0<int(h)<=1594323
assert 9*1594323<M
A=lines('../cost38/residual.txt')
assert len(A)==640 and sum(1+402*int(z[-1]) for z in A)==206464
B=lines('../cost39/pending.txt')
assert B==lines('../cost40/pending.txt')
assert set((w,s,k,'1',flag) for w,s,g,d,k,flag in A if g=='2' and d=='0')>=set(
    (w,s,k,i,str(int(z)//402)) for w,s,k,i,z in B if int(z))
assert all([w,s,'2','0',k] in [r[:5] for r in A] for w,s,k,i,z in B)
C=lines('../cost41/pending.txt')
assert len(C)==len(set(map(tuple,C)))==64 and all(r in B and r[-1]=='0' for r in C)
assert sum(int(r[-1]) for r in lines('../cost39/next.txt') if r[3]=='-1')==25920
assert sum(int(r[-1]) for r in lines('../cost41/results.txt') if r[2]=='-1')==64
assert sum(int(r[-1]) for r in lines('results.txt'))==64
print('pending',206464,25920,64,0)
