"""The delayed gate under raw sign reversal and free second digit."""
from itertools import product
from forms import descend

gate=descend.__globals__['gate']
total=passed=0
for raw in (1,2):
    for xs in product(range(3),repeat=6):
        flags=set()
        for s,h in product((1,2),(-1,1)):
            A=[s*x%3 for x in [2,*xs[:3],0,0,0]]
            B=[s*x%3 for x in [raw,*xs[3:],0,0,0]]
            key=gate(A,B,s*raw%3,h,1)
            flags.add(key[0]=='delayed')
        assert len(flags)==1
        total+=1
        passed+=flags.pop()
print(total,passed)
