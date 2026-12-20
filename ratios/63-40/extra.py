"""Supplement using the general block law in wider/witt-density.md."""
from carry import Q,check_seed,apply
from wider.maps import step,f
a=open('special.txt').read().splitlines()
w=a[0].split()[1]
ds=[int(y.split()[1]) for y in a[1:-1]]
e=int(a[-1].split()[1])
z=check_seed(w,ds,e)
assert Q(e,ds[-1])==Q(72,47)
for block in ['F2','G5','F4','F1']:
    r=Q(z[2],z[1])
    if block[0]=='G':assert f(int(block[1]),r)>Q(3,2)
    z=step(*z,block)
    print(block,len(z[0]),Q(z[2],z[1]))
assert Q(z[2],z[1])==Q(323,220)
z=apply(z,'BSS')
print(len(z[0]),*z,Q(z[2],z[1]))
assert Q(z[2],z[1])==Q(1544,969)
