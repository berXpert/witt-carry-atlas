"""Batch the integer tree by a fixed six-unit prefix. Compare every word."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path
from runpy import run_path
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError('enable assertions')


def batch(prefix):
    return check_output([sys.argv[1],prefix],text=True).splitlines()


support = run_path(str(Path(__file__).resolve().parents[2]/'chapter18/support/check.py'))
table = Path(sys.argv[2]).read_text().splitlines()
assert len(table)==21760
counts = Counter()
n = ties = 0
parents = iter(support['histories'](7))
words = product('12',repeat=15)
with ThreadPoolExecutor(int(sys.argv[3]) if len(sys.argv)>3 else 8) as pool:
    for lines in pool.map(batch,map(''.join,product('12',repeat=6))):
        assert len(lines)==512
        for line in lines:
            w,x,s,p,h,t = line.split()
            word,a,b = next(parents)
            assert w==word==''.join(next(words))
            assert (int(x),int(s))==(a[0],b[0])
            assert p==''.join(str(v) for pair in zip(a[1:],b[1:]) for v in pair)
            n+=1
            if s=='0':
                assert (h,t)==('-','-')
                continue
            assert table[ties]==line,(table[ties],line)
            ties+=1
            counts[int(h),int(t)]+=1
assert n==32768 and ties==len(table)
print(n,'integer parents,',ties,'matching raw heads')
for (h,t),count in sorted(counts.items()):
    print(h,t,count)
