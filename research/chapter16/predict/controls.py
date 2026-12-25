"""Compare every length-12 signed edge with direct length-13 depth."""
from pathlib import Path
from itertools import islice
import sys
folder=Path(sys.argv[1])
with open(folder/'atlas12') as f, open(folder/'atlas13') as g:
    for i,line in enumerate(f,1):
        d,e,p,q=map(int,line.split())
        z,x,y=(int(row.split()[0]) for row in islice(g,3))
        assert (p,q)==(x,y)
        if d!=e:assert z==min(d,e)
    assert i==3**12 and not g.read()
    print(2*i,'signed edges checked')
