from pathlib import Path
import sys, math
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from ranks import pivots
for name in sys.argv[1:]:
    rows=[bytes(map(int,s.split()[0])) for s in open(name)]
    n=len(rows[0])
    assert len(rows)==len(set(rows))==3**n
    ranks=[len(pivots(rows,j,'numeric')) for j in range(1,n+1)]
    print(n,ranks,sum(map(math.log2,ranks)),flush=True)
    assert ranks==[min(3**j,j+1+(3**(n-j)-1)//2) for j in range(1,n)]+[n]
    # The coefficients of X1^s X2 X3^2 ... X_(n-1)^2 for s=2,1.
    # Extract the last probe with last digit zero.
    pair=[]
    for s in (2,1):
        total=0
        for w in range(0,3**n,3):
            x,y = w//3**(n-1), w//3**(n-2)%3
            total += (1 if s==2 else x)*y*rows[w][-1]
        pair.append((-1)**(n-1)*total%3)
    certificate = (Path(__file__).parent/'tail.txt').read_text().splitlines()
    assert [n,*pair]==list(map(int,certificate[n-3].split()))
