"""Direct unprefixed leading terms of the two normalized derivatives."""
from runpy import run_path
from minus import failures
import sys

pairs={w:(t,lead) for w,t,lead in failures()}
load=run_path('../prefix/ties.py')['load']
for w,(a,b) in load(sys.argv[1],dict.fromkeys(pairs,37718)):
    t,lead=pairs[w]
    def euler(row,base):
        return next((k-base,t*k*row[k]%3) for k in range(base,len(row)) if k%3 and row[k])
    u=euler(a,13122)
    v=euler(b,26244)
    assert u[0]+4374>v[0]
    assert v==(11474 if lead==1 else 10994,1)
    print(w,u,v)
