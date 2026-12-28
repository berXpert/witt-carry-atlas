"""Independent ghost checks at the cap 6M-1."""
from subprocess import check_output
import sys
sys.path.insert(0,"../contact38")
from law import graph,hit,val

assert 26244*3**40<2**128 and 20*3**20<2**64
seen=set()
for line in open('sixteen.txt'):
    if line.startswith('['):break
    tail,tie,h,v=line.split()
    if (tie,h) in seen:continue
    seen.add((tie,h))
    w='111110'+tail
    result=check_output([sys.argv[1]],input=f'{w} 26243 2\n',text=True)
    a,b=(bytes(map(int,r)) for r in result.split())
    assert val(a)==8748 and val(b)==17496
    k,c=hit(graph(a[8748:17496],b[17496:],b[17496]))
    assert (61236+k,c)==(int(h),int(v))
    print(w,tie,h,v,flush=True)
assert len(seen)==9
