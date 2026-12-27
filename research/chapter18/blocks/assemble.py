"""Package the three scans. Inputs are the native sparse outputs and resolve.py rows."""
from pathlib import Path
from collections import Counter
import sys
def add(table,w,r,c):
    value=(int(r),int(c))
    assert value[0]>=0 and value[1] in (1,2) and table.setdefault(w,value)==value
def read(file,table):
    for w,r,c in map(str.split,open(file)):add(table,w,r,c)
if __name__=='__main__':
    table={}
    read(sys.argv[1],table)
    for kind in ('align','cut'):
        with open('alignments.txt' if kind=='align' else 'cuts.txt','w') as f:
            for k in range(1,7):
                for row in open(kind+str(k)):
                    w=row.split()[3]
                    print(k,row.rstrip(),*table[w],file=f)
