"""Check a maximal tie with independent integer ghosts."""
from pathlib import Path
from subprocess import check_output
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
lines = Path(__file__).with_name("expected.txt").read_text().splitlines()
rows = [line.split() for line in lines[2:-1]]
assert len(rows) == 268
w,s,j,h,c = max(rows,key=lambda r:int(r[2]))
v = w + ("0211022" if s=="1" else "0122011")
out = check_output([sys.argv[1],v],text=True).strip()
assert out.split() == [v,w[0],s,str(27*2187+int(j)),c], out
print(out)
