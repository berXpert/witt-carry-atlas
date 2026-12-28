from pathlib import Path
from collections import defaultdict,Counter
from itertools import combinations
import sys
root=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(root/'lifts26'),str(root/'lifts25')]
from words import generate
from witness import targets,transport,digits
from stabilizer import first,envelope,step,starts,last
from check import eligible


def allowed(x,start,d,h,j):
    # First coefficient reached by this step. Its minimum is zero
    # whenever the slope is nonzero. Keep all ties otherwise.
    slope=sum(x[i]*((start+i)//k) for k,i in d if i+h*k==j)%3
    return ((-slope*x[j])%3,) if slope else range(3)


def normal(e,y):
    de=envelope(e,1134)
    dy=envelope(y,324)
    choices={(a,b) for a,b,p in starts(e,y)}
    h=2
    while True:
        j=min(162,first(de,h,162))
        m=min(a[:j] for a,b in choices)
        choices={(a,b) for a,b in choices if a[:j]==m}
        if j==162:break
        choices={(step(a,1134,h,c),step(b,324,h,c)) for a,b in choices for c in allowed(a,1134,de,h,j)}
        h+=1
    fixed=first(dy,h,108)>=108
    ys={b for a,b in choices}
    while True:
        i=min(108,first(dy,h,108))
        z=min(b[:i] for b in ys)
        if i==108:return m,z,fixed
        ys={step(b,324,h,c) for b in ys if b[:i]==z for c in allowed(b,324,dy,h,i)}
        h+=1


def collect(words):
    rows=defaultdict(list)
    for (sig,e,y),w in words.items():
        m,z,fixed=normal(e,y)
        rows[sig,m,z].append((e,y,w,fixed))
    return rows
