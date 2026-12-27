"""Enumerate all sparse silent inputs at the cut."""
import sys
from collections import Counter
from runpy import run_path
from subprocess import check_output

if not __debug__:
    raise RuntimeError('enable assertions')
api = run_path('../support/check.py')
for j in range(2,8):
    words = {}
    for w,a,b in api['histories'](j):
        if b[0]!=1:
            continue
        x = a[0]
        if any((a[i]+x*b[i]+(b[i-1] if i>1 else -1))%3 for i in range(1,j+1)):
            continue
        assert b[-1]==0
        c,d,e = (b+(0,))[1:4]
        words[w] = ((2-c*c)%3,c*(d-1)%3,(1-d+c*e)%3)
    data = ''.join(f'{w} {l} {m} {n}\n' for w,(l,m,n) in words.items())
    rows = check_output([sys.argv[1]],input=data,text=True).splitlines()
    assert [r.split()[0] for r in rows]==list(words)
    if j in (4,5):
        with open(f'../contact{j+10}/expected.txt') as saved:
            old = {w[:-12]:(int(r),int(w[0])*int(h)%3)
                   for w,s,r,h in map(str.split,saved)
                   if s=='2' and w.endswith('112112121222')}
        assert old=={w:(int(r),int(t)) for w,r,t in map(str.split,rows)}
    counts = Counter()
    for w,r,t in map(str.split,rows):
        counts[int(r)] += 1
        if int(r) in (-1,51*3**j):
            print(w,r,t,words[w])
    assert -1 not in counts
    print(j,len(rows),sorted(counts.items()),flush=True)
