from dp import G,root,compositions,H
from math import prod
from functools import cache
from pathlib import Path
import re,sys,csv

@cache
def paths(shape):
    if not shape:return {root:"",G[root][1]:"0"}
    t={}
    for x,w in paths(shape[:-1]).items():
        if shape[-1]=='0':
            repeat=set()
            while True:
                x=G[x][1];w+='0'
                if x in repeat: break
                repeat.add(x)
                if x not in t or len(t[x])>len(w):t[x]=w
        else:
            for b in (1,2):
                y=G[x][1+b]
                if y not in t or len(t[y])>len(w)+1:t[y]=w+str(b)
    return t
examples={}
def save(w,d,where):
    a=tuple(map(len,re.findall('[12]+',w)))
    assert sum(a)==7 and prod(map(H,a))<=144,(w,a,d)
    k=(''.join(map(str,a)),d)
    if k not in examples or (len(w),w)<(len(examples[k][0]),examples[k][0]):
        examples[k]=(w,where)
for a in compositions(7):
    if prod(map(H,a))>144: continue
    pat='0'.join('X'*r for r in a)
    for p in [pat,pat+'0']:
        for x,w in paths(p).items():
            if G[x][0]<=243:save(w,G[x][0],'graph')
for row in open('products.txt'):
    p,x,w,d,h=row.split()
    save(paths(p)[int(x)]+w,int(d)*int(h),'product')
if '--early' not in sys.argv:
    finite=0
    for i in range(1):
        lines=Path(f'al{i}').read_text().splitlines()
        assert lines[-1].startswith('done ')
        finite+=int(lines[-1].split()[-1])
        for row in lines:
            if row.startswith('witness'):
                _,s,d,w=row.split();save(w,int(d),'direct')
                assert ''.join(str(len(r)) for r in w.split('0') if r)==s
        for row in open(f'aa{i}'):
            s,*a=row.split()
            assert all((s,int(k.split(':')[0])) in examples for k in a)
    print('Finite leading gaps',finite)
    for row in open('elog'):
        if row.startswith('stationary '):
            _,s,d=row.split()
            a='1'+''.join(str(len(r)) for r in s.split('0') if r)
            assert (a,int(d)) in examples,(s,a,d)
with open('spectrum.csv','w') as f:
    tab=csv.writer(f)
    tab.writerow(['run_lengths','order','interior','case'])
    for (s,d),(w,where) in sorted(examples.items()):tab.writerow([s,d,w,where])
for k in range(4):
    A={(s,d) for s,d in examples if sum(int(r)%2==0 for r in s)==k}
    ds=sorted({d for s,d in A})
    print(k,len({s for s,d in A}),len(ds),ds)
ds=sorted({d for s,d in examples})
print('All',len(ds),ds)
print('Odd',[(d, min((len(w),w,s) for (s,h),(w,v) in examples.items() if h==d)[1:]) for d in ds if d%2])
