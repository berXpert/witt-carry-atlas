"""Replay C14.88 first, then apply its conservative bound to the minimum."""
from math import isqrt
from pathlib import Path
from runpy import run_path
from flint import arb

if not __debug__:
    raise RuntimeError("Enable assertions")
prior = run_path(str(Path(__file__).resolve().parents[1] / "family3/moment.py"))
M = 8533889103720620666
A, B = -2030715, 1025324429728
d = arb(A*A-4*B).sqrt()
v = (d-A)/2
omega = arb.pi()/v.sqrt().agm(d.sqrt())
# C14.88 uses the lower bound 0.00108805 on the pre-minimal period.
assert arb("0.00465233") < omega < arb("0.00465234")
print("Minimum conductor", M)
updates = sum(prior["budget"](M,n) for n in (2,3))
assert updates == 1051661555784
print("updates, maximum Fourier index", updates, 81*(isqrt(25*M)+1))
print("reduction factor between", prior["total"]//updates, "and", prior["total"]//updates+1)
