"""Seed count and density recurrence. Run in the Cycle 2 scratch directory."""
from collections import Counter
counts=Counter()
for line in open('s10'):
    w,a,b=line.split()
    if any(a[324+i]!='0' for i in range(1,17) if i%3):
        counts[bool((int(w[3])-sum(map(int,w[4::2])))%3)]+=1
z,t=counts[False],counts[True]
assert (z,t)==(96,136)
for n in range(10,21,2):
    print(n,z,t,2**(n-2)-z-t)
    z,t=2*t,2*z+t
