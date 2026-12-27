"""All incoming rows at 709 through parent cutoff 249."""
from pathlib import Path
from runpy import run_path
import sys

here=Path(__file__).resolve().parent
deep=run_path(str(here.parent/"decoder/deep.py"))["deep"]
spectrum=run_path(str(here.parent/"scaling/transport.py"))["spectrum"]
G=(162,216,234,240,242)
E=(378,396,402,404,*range(405,412))
if not __debug__:
    sys.exit("enable assertions")
data={}
for w,s,g,e,b in deep(249):
    assert all(i+162 in G for i,x in enumerate(g[:81]) if x)
    assert all(i+324 in E for i,x in enumerate(e) if x)
    key=(s,*(g[i-162] for i in G),*(e[i-324] for i in E))
    j,c=spectrum(3,g[:81],e[:81])
    out=(b,j,c)
    assert data.setdefault(key,(out,w))[0]==out
print("s",*(f"g{i}" for i in G),*(f"E{i}" for i in E),"digit J c word")
for k,(out,w) in sorted(data.items()):
    print("".join(map(str,k)),*out,w)
