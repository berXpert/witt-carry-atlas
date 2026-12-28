"""Generate the full samples once, caching projected jets for replay."""
from concurrent.futures import ThreadPoolExecutor
from collections import defaultdict
from pathlib import Path
import sys
from rows import np,check_output,silent,extend,graph,arbitrary


def compute(w):
    m = 3**(len(w.lstrip('0'))//2)
    data = check_output([sys.argv[1]],input=f'{w} {8*m-1} 2\n'.encode())
    a,b = (np.frombuffer(s,dtype=np.uint8).astype(np.int32)-48 for s in data.split())
    assert len(a)==len(b)==8*m
    return a[2*m:6*m],b[4*m:]


def build(n):
    m=3**(n//2)
    prefixes=defaultdict(list)
    for w in silent(n):
        for z in range(5):
            prefixes['0'*z+w[:-2]].append('0'*z+w)
    data={}
    with ThreadPoolExecutor(max_workers=5) as pool:
        for p,(a,b) in zip(prefixes,pool.map(compute,prefixes)):
            for w in prefixes[p]:
                x,s,r,c,e,h=graph(*extend(a,b,m//3,w[-2:],2*m),m)
                data[w]=np.concatenate(([x,s,r,c],e,h)).astype(np.int32)
    np.savez(Path(sys.argv[2])/str(n),**data)


if __name__=='__main__':
    for n in map(int,sys.argv[3:]):
        build(n)
