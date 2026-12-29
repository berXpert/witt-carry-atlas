"""Reinstate the raw letters before routing. Coalesce exact form records."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path
from subprocess import Popen,PIPE,run
import sys
root=Path(sys.argv[1])

def route(i):
    out=root/f'packed{i}'
    with (root/f'hist{i}').open('w') as hist, out.open('w') as dst:
        with Popen([sys.executable,'-B','pack.py'],stdin=PIPE,stdout=dst) as pack:
            with Popen([str(root/'form')],stdin=PIPE,stdout=pack.stdin,stderr=hist) as form:
                for row in (root/f'part{i}').open('rb'):
                    template=row.replace(b'*',b'%c')
                    for letters in product((49,50),repeat=row.count(b'*')):
                        form.stdin.write(template%letters)
            assert form.returncode==0
        assert pack.returncode==0

with ThreadPoolExecutor(4) as ex:list(ex.map(route,range(8)))
hist=Counter()
for i in range(8):
    for line in (root/f'hist{i}').read_text().splitlines():
        *k,n=map(int,line.split())
        hist[tuple(k)]+=n
for k,n in sorted(hist.items()):print(*k,n)
assert sum(hist.values())==31388408
for d,target in enumerate((29750720,1629560,7680,448)):
    assert sum(n for k,n in hist.items() if k[0]==d)==target
