"""Cross-check the first positive zero count with integer ghost rows."""
from functools import lru_cache
from pathlib import Path
import subprocess
import sys
from jobs import paths, predict, quiet, slots, words


@lru_cache(None)
def short(p):
    n = 3**(len(p)//2)
    cap = 5*n + 2*n//3 - 1
    data = subprocess.check_output([sys.argv[1]], input=f"0{p} {cap} 2\n", text=True)
    A,B = [list(map(int,v)) for v in data.split()]
    assert len(A) == len(B) == cap+1
    return A[3*n:3*n+2*n//3], B[5*n:]


predict.short = short
by_sign = {x:list(paths(x)) for x in (1,2)}
for j in range(3):
    winners = []
    record = 51*81*3**j
    for w in words(9):
        A,B = slots(w)
        for z,t in by_sign[A[0]][j]:
            if B[0] != z or not quiet(*slots(w+t)):
                continue
            L = predict.project(w+t)[2]
            assert min(L) <= record
            if min(L) == record:
                assert L[record] == 1
                winners.append(w+t)
    expected = [line.split()[-1] for line in Path('expected.txt').read_text().splitlines()
                if line.startswith(f'set 1 {6+j} ')]
    assert sorted(winners) == expected
    print(j+6, len(winners))
