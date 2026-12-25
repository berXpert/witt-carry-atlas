"""Read just the Chapter 15 numeric probes on every ternary input."""
from pathlib import Path
from math import log2
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from ranks import pivots, responses

for n in range(1,7):
    m=n+1
    degrees=[3**m-3**i-2*(m-i) for i in range(1,m)]
    table=[bytes(row[j] for j in degrees) for row in responses(n)]
    assert len(set(table))==3**n
    ranks=[len(pivots(table,k,'numeric')) for k in range(1,m)]
    assert ranks[-1]==n
    assert ranks[:-1] == [min(3**j,j+1+(3**(n-j)-1)//2) for j in range(1,n)]
    print(n, len(table), *ranks, '|', f'{sum(map(log2,ranks)):.6f}',
          f'{n*m*log2(3)/2:.6f}')
