"""Fold identical records with their multiplicities."""
from collections import Counter
import sys
counts=Counter()
for line in sys.stdin:
    i,t,k,*_=line.split()
    assert len(t)==66
    counts[i,t,k]+=1
for (i,t,k),n in counts.items():
    print(i,t+str(n),k,0,0)
