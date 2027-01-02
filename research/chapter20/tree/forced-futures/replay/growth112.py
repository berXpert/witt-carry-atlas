import sys
import numpy as np
from fractions import Fraction as F
sys.path.insert(0,'g')
import certificate as ce
import os
if os.path.exists("trace624.py"):
 from route112 import upgrade112
 upgrade112(None)
ce.growth(np.load('new112.npy'),(1,1,1),'0.99997312232')
for u,v in [('2.4362','0.40526'),('2.5329','0.423')]:
 assert ce.log_bounds(F(u))[1]<2*F(v)*ce.log_bounds(3)[0]
for i in [18,19,20]:assert not open('rem112'+str(i)).read().strip()
assert len(set(open('rem11221')))==12772
