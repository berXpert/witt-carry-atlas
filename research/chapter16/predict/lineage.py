"""Separate literal first failures from final-digit substitutions."""
from pathlib import Path
from collections import Counter
from candidates import neg
bad=set()
for line in Path(__file__).with_name('results.txt').read_text().splitlines():
    if line.startswith('summary'):continue
    bad.add(line.split()[0])
def source(w):
    return w[:-3]+w[-2] if len(w)>=3 and w[-1]!='0' and w[-3:]==w[-1]+neg(w[-1])+w[-1] else ''
def classify(w):
    if any(w[:k] in bad for k in range(1,len(w))):return 'earlier'
    if source(w) in bad:return 'substituted'
    return 'neither'
for n in range(7,14):
    print(n,Counter(classify(w) for w in sorted(bad) if len(w)==n))
    print('neither',*[w for w in sorted(bad) if len(w)==n and classify(w)=='neither'])
