"""Read original final responses, test E directly on the noncube slots."""
from pathlib import Path
from runpy import run_path
import sys

raw=run_path(str(Path(__file__).resolve().parents[1]/'compose/check.py'))['raw']
if not __debug__:
    raise RuntimeError('Enable assertions')
for end in ('1','2'):
    w,a,b=next(sys.stdin).split()
    assert w=='211112122112121111'+end
    A,B=list(map(int,a)),list(map(int,b))
    assert len(A)==len(B)==101579 and not any(A[:39366]) and not any(B[:78732])
    x,s,C=raw(A,B,19683)
    print(w,x,s,C)
    assert (x,s)==(1,1) and C==(((101578,2),) if end=='1' else ())
