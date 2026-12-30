"""Gather depth-13 A,B jets and check their orders against the complete atlas."""
from collections import defaultdict
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import subprocess
import sys

def classify(x,h,p,q):
    if x==h:
        return 'equal', (3*x+1)//2
    if h==2*x and 4*max(p,q)==9*x:
        return 'boundary', 3*x
    if 2*h==3*x or 7*h==9*x or 5*h==6*x:
        return 'ordinary', 2*h
    return None,0

def batches(directory):
    jobs = defaultdict(list)
    with (directory/'atlas13').open() as stream:
        for i,row in enumerate(stream):
            if not i%3:
                continue
            x,h,p,q=map(int,row.split())
            kind,cap=classify(x,h,p,q)
            if kind:
                jobs[64*((cap+63)//64)].append((i,x,h,p,q,kind))
    assert i+1==3**13
    for cap,group in sorted(jobs.items(),reverse=True):
        for j in range(0,len(group),700):
            yield cap,group[j:j+700]

def run(args):
    cap,group=args
    # At a boundary or an ordinary candidate both orders are strictly below cap.
    data=f'13 {cap} {len(group)}\n'+' '.join(str(g[0]) for g in group)+'\n'
    lines=subprocess.check_output([sys.argv[2]],input=data,text=True).splitlines()
    for (i,x,h,p,q,kind),line in zip(group,lines,strict=True):
        j,d,e,a,b=line.split()
        assert (i,x,h)==tuple(map(int,(j,d,e)))
        assert x+len(a)==h+len(b)==cap
    return ''.join(f'{row[5]} {row[3]} {row[4]} {line}\n'
                   for row,line in zip(group,lines,strict=True))

if __name__=='__main__':
    if not __debug__ or len(sys.argv)!=4:
        raise SystemExit('Use python3 -B generate.py ATLAS JETS JOBS with assertions')
    with ThreadPoolExecutor(int(sys.argv[3])) as pool:
        for block in pool.map(run,batches(Path(sys.argv[1]))):
            sys.stdout.write(block)
            sys.stdout.flush()
