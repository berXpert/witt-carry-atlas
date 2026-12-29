"""Find candidates at zero and one, then replay for every representative."""
from collections import Counter
from pathlib import Path
import sys,subprocess
d=Path(sys.argv[1])
def scan(n,name):
    logs=d/name
    logs.mkdir(exist_ok=True)
    subprocess.run([sys.executable,'-B','stops.py',str(d/'rows'),str(d/name.replace('logs','minus')),str(n),str(logs)],stdout=subprocess.DEVNULL,check=True)
    return [collect(logs/str(i)) for i in range(n)]

def collect(path):
    out=Counter()
    for line in path.read_text().splitlines():
        a,b,c,r=line.split()
        out[a,b[:69],c,r]+=int(b[69:])
    return out
sample=scan(2,'logs')
with (d/'minus-small').open('w') as out:
    for a,b,c,r in sorted(set(sample[0])|set(sample[1])):
        print(a,b+str(max(x[a,b,c,r] for x in sample)),c,0,0,file=out)
rows=scan(403,'logs-small')
assert rows[:2]==sample
for i,row in enumerate(rows):assert row==sample[bool(i)],i
for name,row in zip(('zero','positive'),sample):
    print(name,len(row),sum(row.values()))
    with open(name+'.txt','w') as out:
        for (a,b,c,r),v in sorted(row.items()):print(a,b,c,r,v,file=out)
