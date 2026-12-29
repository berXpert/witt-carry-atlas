"""D11 certificate on the minimal normalized D10 vectors."""
import sys
import numpy as np

if not __debug__:
    raise RuntimeError('assertions required')
X=np.load(sys.argv[1]).astype(np.int32)
assert X.shape==(1024,675)
R=X.copy()
R[:,1::2]=R[:,1::2]*2%3
assert np.all(X[:,135]==2) and np.all(R[:,135]==1)
assert np.array_equal(X[:,:135],R[:,:135])

def size(rows):
    return len(np.unique(rows,axis=0))

S=[485,569,632,638,650,653,665,668,671,674]
assert size(np.vstack((X[:,S],R[:,S])))==2048
print('signed representatives',2048,'slots',S)
for parity,expected in enumerate((1012,514)):
    assert size(X[:,parity::2])==expected
    print('parity',parity,'classes',expected)

# Compressed coefficients are indexed by 155+3j.
code='020000200101010001111101011021210021001222012212121100220220012022022101001011020212222011000010100221021220212212002112001202201110000222211101112102212100100120101002000002'
f=np.array(list(map(int,code)))
T=[620,638,650,659,662,668,671]
assert size(np.column_stack((X[:,T],X[:,155::3]@f%3)))==1024
print('oriented slots',T,'plus one form of support',np.count_nonzero(f))

# Each singleton difference forces its only slot. Test by deleting that slot.
forced=[668,671,674]
for j in forced:
    assert size(np.delete(X,j,axis=1))<1024
u,v=np.triu_indices(len(X),1)
h=np.ones(len(u),dtype=bool)
for j in forced:
    h&=X[u,j]==X[v,j]
pairs=np.packbits(X[u[h]]!=X[v[h]],axis=1,bitorder='little')
edges=sorted({int.from_bytes(x,'little') for x in pairs},key=lambda x:(bin(x).count('1'),x))
assert edges[0]
print('forced',forced,'residual pairs',len(pairs),'distinct constraints',len(edges))

def possible(rows,budget):
    if not rows:
        return True
    used=0
    left=budget
    for r in rows:
        if not r&used:
            used|=r
            left-=1
            if left<0:
                return False
    choices=rows[0]
    while choices:
        bit=choices&-choices
        if possible([r for r in rows if not r&bit],budget-1):
            return True
        choices-=bit
    return False

assert not possible(edges,6)
print('nine coordinates excluded')
