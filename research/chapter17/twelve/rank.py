import numpy as np
def eliminate(v, basis, degree=0):
    """Insert a column or query its first span membership (degree=0)."""
    a, b = v
    last = 0
    while a | b:
        i = (a | b).bit_length()-1
        if b >> i:
            a, b = b, a
        if i not in basis:
            assert degree
            basis[i] = (a, b, degree)
            return
        # Add negative pivot column. Masks z,t mark zeros.
        d, c, j = basis[i]
        last = max(last, j)
        z, t = ~(a | b), ~(c | d)
        a, b = (a&t)|(c&z)|(b&d), (b&t)|(d&z)|(a&c)
    return last



def rank(X):
    basis={}
    for c in X.T:
        eliminate(tuple(int.from_bytes(np.packbits(c==v,bitorder='little').tobytes(),'little') for v in (1,2)),basis,1)
        if len(basis)==len(X):break
    return len(basis)
X=np.memmap('rows',dtype='u1',mode='r',shape=(531441,1151))
for d in range(990,982,-1):
    print(d,rank((X[:,d-2]-48).reshape(729,729)),flush=True)
p,q=np.loadtxt('atlas12',dtype=int,usecols=(2,3)).T
print('direct',rank((p!=q).reshape(729,729)))
