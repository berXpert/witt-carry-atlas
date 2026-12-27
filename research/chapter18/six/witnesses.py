"""Reproduce all signed scale-nine unit rows with direct integer ghosts."""
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("Enable assertions")
here = Path(__file__).resolve().parent
arc = run_path(str(here.parent/"arcs/check.py"))
pair = arc["ghost_reader"](651)
first, power, signed = (arc[key] for key in ("first","power","signed"))
rows = set()
for w in ("101012221112","101012221221","101022122222",
          "202011111111","202021111112","202021111221"):
    u,v = pair(w[:-2])
    assert first(u)[0] == 144 and first(v)[0] == 216
    x,y = pair(w)
    d,alpha = first(x)
    e,beta = first(y)
    assert (d,e) == (567,648)
    a,b = map(lambda digit: signed(int(digit)),w[-2:])
    p,q = power(x[d:d+4],8,3),power(y[e:e+4],7,3)
    for lam in (1,-1):
        j,c = first([r-lam*s for r,s in zip(q,p)])
        rows.add((a,b,lam,alpha,beta,j))
        print(w,lam,alpha,beta,j,c)
expected = (here/"nine.txt").read_text().splitlines()[6:]
assert rows == {tuple(map(int,line.split())) for line in expected}
assert len(rows)==12
