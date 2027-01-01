"""Verify the growth bound on the supplied labeled graph."""
from fractions import Fraction as Q
import sys
import numpy as np
sys.path.insert(0, "../..")
from check_gold import log_bounds
g=np.load("latest.npz")
A=g["A"]
assert A.shape==(189328,3) and 0<=int(g["z"])<len(A)
assert A.min()==-1 and A.max()<len(A)
v=np.ones(len(A)+1,dtype=object)
v[-1]=0
for _ in range(160):
    v[:-1]=v[A].sum(axis=1)
assert min(v[:-1])>0
w=v[A].sum(axis=1)
ratio=Q(293722196633110,10**14)
assert (w*ratio.denominator >= v[:-1]*ratio.numerator).all()
assert log_bounds(ratio)[0]/log_bounds(Q(3))[1]>Q(9807502030924,10**13)
print("189328 rows, strict dimension lower bound > 0.9807502030924 given the local lemmas")
