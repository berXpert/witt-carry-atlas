from pathlib import Path
import os
DATA = Path(os.environ["WITT17_DATA"])
import numpy as np
from itertools import combinations,product
def read(n):
 r=(DATA/f'{n}.tsv').read_text().splitlines()
 A=list(map(int,r[0].split()))
 rows=[l.split() for l in r[1:]]
 x,y=[np.array([list(map(int,l[i])) for l in rows],dtype=np.int32) for i in [2,3]]
 w=(x!=y).sum(1)
 return A,x,y,w
def context(n):
    import gzip
    raw=gzip.decompress((DATA/f'{n}.ctx.gz').read_bytes()).decode().splitlines()
    J=list(map(int,raw[0].split()))
    z=np.frombuffer(''.join(raw[1:]).encode(),dtype=np.uint8).reshape(-1,len(J)).astype(np.int32)-48
    return J,z
