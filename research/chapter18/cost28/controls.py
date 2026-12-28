"""Check all two-digit extensions of the previous four longest raw prefixes."""
from itertools import product
from pathlib import Path
from collections import Counter
from descend import step
import sys

jobs=Path(sys.argv[1]).read_text().splitlines()
for line in Path('../cost27/expected.txt').read_text().splitlines():
    if not line.startswith('long'):continue
    _,prefix,tail,oldp=line.split()
    assert not any(j.startswith(prefix+' '+tail) for j in jobs)
    w=''.join(str(1+int(x)) for x in f'{int(prefix):011b}')+tail
    counts=Counter()
    for a,b,p in product((1,2),repeat=3):
        digits=list(map(int,w))+[a,b]
        A,B=(3-digits[0],),(digits[0],)
        for i,j in zip(digits[1::2],digits[2::2]):A,B=step(A,B,i,j)
        l=A[0]
        s=(p-B[0])%3
        if not s:
            counts['zero sign']+=1
            continue
        v=s*(B[1]+p*l*A[1])%3
        if not (s*l*(v-s*p)+v-l*A[1])%3:
            counts['no q']+=1
            continue
        k=next(i for i in range(2,14) if (B[i]+p*l*A[i])%3)
        counts['slot',k]+=1
    print(w,counts)
