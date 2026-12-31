import numpy as np
from math import comb
from collections import Counter
def response(w):
 m=len(w)+1;n=3**m;M=n*3
 def pw(v,p):
  for _ in range(p):v=np.convolve(np.convolve(v,v)%M,v)%M
  return v
 prev=[]
 for j in range(1,m+1):
  d=3**j;v=np.zeros(d,dtype='int64');v[1:]=[-comb(d,i)%M for i in range(1,d)]
  for k,u in enumerate(prev,1):
   y=pw(u,j-k);y[0]=0;v[:len(y)]-=3**k*y
  v%=M
  assert not (v%3**j).any()
  r=v//3**j
  if j<m:r[0]=int(w[j-1])
  prev.append(r)
 return r%3

if __name__ == '__main__':
    import csv
    from pathlib import Path
    words = [''.join(str(i//3**j % 3) for j in range(4)) for i in range(81)]
    rows = np.array([response(w) for w in words])
    with (Path(__file__).resolve().parents[1]/'data'/'seeds.csv').open() as f:
        seeds = list(csv.DictReader(f))
    for i, row in enumerate(rows):
        order = next(j for j in range(243)
                     if sum(int(x)*comb(k,j) for k,x in enumerate(row)) % 3)
        assert (int(seeds[i]['order0']), int(seeds[i]['order1'])) == (np.flatnonzero(row)[0], order)
    distances = np.count_nonzero(rows[:,None,:] != rows[None,:,:], axis=2)
    within = [distances[i,j] for i in range(81) for j in range(i) if (i-j)%27==0]
    outside = [distances[i,j] for i in range(81) for j in range(i) if (i-j)%27]
    assert (min(within), max(within), min(outside)) == (87,117,120)
    print('Closest to 35', sorted((int(d),i) for i,d in enumerate(distances[35]) if i!=35)[:5])
