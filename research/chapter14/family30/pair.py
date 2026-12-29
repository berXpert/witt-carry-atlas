"""C14.196 numerical margins with a designated nonzero corrected pair."""
from fractions import Fraction as Q
from pathlib import Path
from runpy import run_path
from contextlib import redirect_stdout
from io import StringIO

if not __debug__:
    raise RuntimeError("enable assertions")

d = Path(__file__).resolve().parent.parent / "comparison28"
with redirect_stdout(StringIO()):
    grid = run_path(str(d/"check.py"))
V,h,L,mu,J = map(Q,("9",".70","1.63","9.60","3.40"))
penalty = grid["penalty"](V,h)
assert penalty < J
threshold = mu*V/(V-h)-1+penalty
assert threshold < 13
print(grid["n"], "penalty <",grid["upper"](penalty),"threshold <",grid["upper"](threshold))

b = sum(map(Q,(".0004",".0006",".0008",".001",".1801",".1802")))
assert b==Q(".3631")
area = 2-4*Q(".0005")
saving = (area-L-b-Q(".0001"))/2-Q(".0001")
assert saving>=Q(".0023")
assert L*mu>Q("15.64") and V>Q("4.27") and 0<h<V-1
w = L*(V-h)/V
assert Q(".1802")<L/V<w<Q("1.89")
print("level saving",saving,"size slack",L*mu-Q("15.64"),"cutoffs",L/V,w)
for size,doubles,excluded in [("7.82",0,9),("15.64",0,14),("7.82",1,8),("15.64",2,13)]:
    margin = excluded-(J+(Q(size)-4*doubles)/w+2*doubles)
    assert margin>0
    print("size",size,"doubles",doubles,"gap below",excluded,margin)
