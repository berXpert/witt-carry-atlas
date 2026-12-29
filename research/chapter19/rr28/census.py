"""Project the RR25 integer ghost census to the four RR28 cuts."""
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv)!=3:
    raise SystemExit('usage: python3 -B census.py ghost output-directory')
audit = run_path(str(Path(__file__).resolve().parents[1]/'rr25/review/check.py'))
_,R = audit['census']()
for cut,n in [(33,132),(36,276),(42,276),(45,708)]:
    m = 6+cut//3
    keys = sorted({p[:m]+p[24:24+m] for p in R})
    print(cut,len(keys))
    assert len(keys)==n
    (Path(sys.argv[2])/f'{cut}.txt').write_text(''.join(''.join(map(str,p))+'\n' for p in keys))
