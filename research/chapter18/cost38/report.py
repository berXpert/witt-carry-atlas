"""Summarize the two signed histograms and the actual early-stop scans."""
from collections import defaultdict
from pathlib import Path

for side in ['control','plus-control','minus','plus']:
    stats=defaultdict(list)
    for line in Path(side+'.txt').read_text().splitlines():
        d,k,guard,last,num=map(int,line.split())
        stats[d].append((k,guard,last,num))
    print(side)
    total=0
    for d,v in sorted(stats.items()):
        count=sum(t for k,g,j,t in v)
        total+=count
        print('depth',d,count,'maximum K',max(k for k,g,j,t in v),
              'last',max(j for k,g,j,t in v),'potential guards',sum(t*g for k,g,j,t in v))
    if side in ('control','plus-control'):continue
    hits=[]
    blocks=0
    for line in Path(side+'-scan.txt').read_text().splitlines():
        if line.startswith('count'):
            n=int(line.split()[1])
            assert sum(t for d,k,h,t in hits)==n
            assert not any(h==-2 for d,k,h,t in hits)
            if side=='minus':assert n==total*(403 if blocks else 1)
            print(('all' if blocks else 'no zeros'),n,'largest hit',max(h for d,k,h,t in hits),
                  'silent',[(d,k,t) for d,k,h,t in hits if h==-1])
            blocks+=1
            hits=[]
        else:hits.append(tuple(map(int,line.split())))
    assert blocks==2 and not hits

# Every silent record of the first pass must be accounted for exactly.
from collections import Counter
def blocks(path):
    bucket=Counter()
    for line in Path(path).read_text().splitlines():
        if line.startswith('count'):
            assert sum(bucket.values())==int(line.split()[1])
            yield bucket
            bucket=Counter()
        else:
            a,b,c,n=map(int,line.split())
            bucket[a,b,c]+=n

boundary=Counter()
for line in Path('boundary.txt').read_text().splitlines():
    prefix,k,hit,trit,num=map(int,line.split())
    assert trit in (1,2) and 729*hit==730*k
    boundary[prefix,2212,-k]+=num
other=Counter()
for line in Path('silent.txt').read_text().splitlines():
    prefix,t,k=line.split()
    h=next(h for h in (6,7) if 729*3**h==int(k))
    def order(poly):return len(poly)-len(poly.lstrip('0'))
    assert t[44:46]=='00' and order(t[4:24])==h+1 and order(t[24:44])==h
    other[int(k)]+=int(t[66:])
assert other=={531441:320,1594323:320}
positive=Counter()
for line in Path('positive.txt').read_text().splitlines():
    assert line in Path('silent.txt').read_text().splitlines()
    prefix,t,k=line.split()
    positive[int(k)]+=int(t[66:])
assert positive=={531441:256,1594323:256}
wide=list(blocks('wide.txt'))
assert len(wide)==2
for copies,(original,extended) in zip((0,402),zip(blocks('minus-scan.txt'),wide)):
    pending=Counter()
    for (d,k,h),num in original.items():
        if h==-1:pending[k]+=num
    left=Counter()
    for (a,b,h),num in extended.items():
        assert h!=-2
        if h<0:
            left[a,b,h]+=num
            pending[-h]-=num
        elif b and h==b:
            pending[b]-=num
    expected=Counter({k:n+copies*positive[k] for k,n in other.items()})
    assert +pending==expected and all(n>=0 for n in pending.values()),pending
    assert left==boundary,(left,boundary)
    print('wide',sum(extended.values()),'direct',sum(left.values()),'unresolved',sum(pending.values()))
