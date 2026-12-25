"""Traverse selected continuations using the earlier GMP sampler."""
import subprocess,sys
from concurrent.futures import ThreadPoolExecutor
from collections import defaultdict
from branches import roots,neg
from itertools import product
def run(item):
    (n,_,_),vs=item
    cap=max(vs.values())
    while True:
        proc=subprocess.run([sys.argv[1],str(n),str(cap)],input='\n'.join(vs)+'\n',capture_output=True,text=True)
        if proc.returncode==0:
            assert len(proc.stdout.splitlines())==len(vs)
            return proc.stdout
        if cap>=32768:raise RuntimeError(proc.stderr)
        cap*=2

jobs=defaultdict(dict)
for w,(d,D,*_) in roots():
    for k in (1,2):
        for suffix in product('012',repeat=k):
            u=w+''.join(suffix)
            for v,x in ((u,d),(neg(u),D)):
                jobs[len(v),v[:7],x//450][v]=(6 if k==1 else 10)*x+1
with ThreadPoolExecutor(max_workers=6) as pool:
    for rows in pool.map(run,sorted(jobs.items())):print(rows,end='',flush=True)
