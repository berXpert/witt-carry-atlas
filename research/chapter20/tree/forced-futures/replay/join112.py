from collections import Counter
import sys
from pathlib import Path
def trie(rows):
 return sorted({w[:i]for w in rows for i in range(1,21)})
def read(path):return {w:int(v)for w,v in map(str.split,open(path))}
words=sorted(w for w in read('direct112.0') if len(w)==20) if '--assemble' not in sys.argv else Path('rem18420').read_text().split()
assert len(words)==112
if '--assemble' in sys.argv:
 for i,path in enumerate(('p112zero','p112one')):
  data=read(path)
  for stem in ('small','hard','other'):
   for w,d in read(stem+str(i)).items():
    assert data.setdefault(w,d)==d
  assert sorted(data)==trie(words)
  Path('direct112.'+str(i)).write_text(''.join(f'{w} {data[w]}\n'for w in sorted(data)))
A,B=map(read,['direct112.0','direct112.1'])
assert sorted(A)==sorted(B)==trie(words)
for w in A:assert 2*A[w]==5*B[w]>0,(w,A[w],B[w])
print('prefixes',len(A),'terminals',len(words),Counter(A[w]for w in words))
for key,cond,k,l in [('base',lambda w:w.startswith(('0','10')),200000,80000),('small',lambda w:w.startswith('20'),110000,50000),('hard',lambda w:w.startswith(('12','21')),405000,162000)]:
 group=[w for w in words if cond(w)]
 rows=trie(group)
 Path(key+'.in').write_text(''.join(w+'\n'for w in group))
 for i,U in enumerate((A,B)):
  assert max(U[w]for w in rows)<[k,l][i]
  Path(key+'.'+str(i)).write_text(''.join(f'{w} {U[w]}\n'for w in rows))
 print(key,len(group),len(rows))
