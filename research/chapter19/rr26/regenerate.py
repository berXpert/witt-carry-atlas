"""Recreate the distinct residual keys without running the full RR25 rank audit."""
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B regenerate.py ghost')
rr25 = run_path(str(Path(__file__).resolve().parents[1]/'rr25/review/check.py'))
G,R = rr25['census']()
_,parents = rr25['project'](G,R,24,False)
rows = sorted({p[:-2] for p in parents})
assert len(rows)==len(parents)==720
for p in rows:
    print(''.join(map(str,p)))
