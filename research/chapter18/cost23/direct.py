"""Independent controls for the eight matching row-19 prefixes."""
from runpy import run_path
import sys

load=run_path('../prefix/ties.py')['load']
previous=run_path('../cost22/minus.py')['failures']
cases={w+str(t)*2:lead for w,t,lead in previous()}
# Vary the data at both input rows, checking the normalized Euler terms.
def first(series):
    return next((i,x%3) for i,x in enumerate(series) if x%3)
def derivative(row,base,s):
    return [(s*i*c)%3 for i,c in enumerate(row[base:])]
jobs={w:116000 for w in cases}
for w,(u,v) in load(sys.argv[1],jobs):
    s=3-int(w[-1])
    du=derivative(u,39366,s)
    dv=derivative(v,78732,s)
    lead=(1-cases[w])%3
    i,c=first(du)
    j,d=first(dv)
    assert j==i+13122
    if lead:
        combined=dv[:]
        for k in range(13122,len(dv)):
            combined[k]+=lead*du[k-13122]
        result=first(combined)
        assert lead*c%3==d and result==(j,2*d%3)
    else:
        result=(j,d)
    print(w,'du',i,c,'dv',j,d,'result',*result)
