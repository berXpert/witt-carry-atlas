"""Independent integer ghosts for both claims."""
import sys
from subprocess import check_output
sys.path.insert(0,'../contact38')
from controls import rows,direct
from law import val,mul,sub,graph,hit
from fourteen import law


def derivative(a):
    return bytes(i*t%3 for i,t in enumerate(a))


def ratio(H,E):
    a,b=derivative(H),derivative(E)
    i,j=val(a),val(b)
    a,b=a[i:],b[j:]
    v=[]
    for k in range(min(len(a),len(b))):
        v.append((a[k]-sum(v[r]*b[k-r] for r in range(k)))*b[0]%3)
    return i-j,[(n,t) for n,t in enumerate(v[:73]) if t]


def visible(a):
    j=val(derivative(a))
    return j,a[j]


for w in ['0'*20+'12221012112','0'*19+'12221012212',
          '11111012112','11111012211','11111012212']:
    A,B=rows(w,971)
    E=sub(B,mul(A,A,972))
    H=bytes(2268)+direct(w,162)
    print(w,visible(H),visible(E),visible(A),visible(B),H[2268],E[756])
    print('ratios',ratio(H,E),ratio(H,A[:648]))
    for j in '12':
        k,t=hit(direct(w+'2'+j,486))
        print('2'+j,k+6804,t)

assert 8748*3**36<2**128 and 18*3**18<2**64
seen=set()
for line in open('fourteen.txt'):
    if line.startswith('['):break
    tail,tie,h,v=line.split()
    if (tie,h) in seen:continue
    seen.add((tie,h))
    w='111110'+tail
    result=check_output([sys.argv[2]],input=f'{w} 8747 2\n',text=True)
    a,b=(bytes(map(int,r)) for r in result.split())
    assert val(a)==2916 and val(b)==5832
    k,c=hit(graph(a[2916:5832],b[5832:],b[5832]))
    assert (20412+k,c)==(int(h),int(v))==law(*map(int,tail))[1:]
    print(w,tie,h,v)
assert len(seen)==7
