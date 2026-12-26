"""Disjoint certificates for a matched two-site layout."""
import sys,numpy as np
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'truncate'))
from check import eliminate
X=np.frombuffer((Path(sys.argv[1])/'w22').read_bytes(),dtype=np.uint8).reshape(3**11,1023)[:,:-1]-48
# Each column of the flattening fixes suffix and degree.
for j in [5,6]:
    A=X.reshape(3**j,3**(11-j),-1)
    for parity in [0,1]:
        basis={}
        rng=np.random.default_rng(2200+j)
        for d in range(756-parity,0,-2):
            B=A[:,:,d-1].T
            M=[np.packbits(B==v,axis=1,bitorder='little') for v in (1,2)]
            for i in rng.permutation(len(B)):
                eliminate(tuple(int.from_bytes(a[i].tobytes(),'little') for a in M),basis,1)
                if len(basis)==len(A):break
            if len(basis)==len(A):break
        print(j,757-parity,d+1,len(basis),flush=True)
