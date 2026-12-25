"""Compare two observations of the same lexicographic ternary words."""
from itertools import product, combinations
from pathlib import Path
import sys
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'layout'))
from layout import table,rank

t=table(sys.argv[1]).astype(int)
mirror=lambda s:s.translate(str.maketrans('12','21'))
words=[''.join(w) for w in product('012',repeat=7)]
data=Path(sys.argv[2]).read_text().splitlines()
assert len(data)==len(words)
orders=dict(zip(words,[tuple(map(int,row.split())) for row in data]))
failed={w for w,(_,_,x,y) in orders.items()
        if x!=y and (y,x)!=orders[mirror(w)][2:]}
failed |= {mirror(w) for w in failed}
assert failed=={'1222111','1222211','2111122','2111222'}
for w in sorted(failed): print(w,*orders[w])
F=t[:,-1].reshape(27,81)
k=np.array(list(map(int,'200112212200221112101021111')))
assert rank(F)==26 and np.all(k@F%3==0)
assert np.count_nonzero(k)==21
assert all(k[int(w[:3],3)]==2 for w in failed)
def mask(ws):
    return np.array([int(w in ws) for w in words]).reshape(F.shape)
H=mask(failed)
assert rank(np.hstack([F,H]))==27
assert rank(F[:,~H.any(axis=0)])==26
assert rank(F[~H.any(axis=1)])==25
units=lambda n:[i for i in range(3**n) if '0' not in words[i][-n:]]
assert rank(F[np.ix_(units(3),units(4))])==8
assert rank(F[:,units(4)])==9
# Each of the four distinct suffixes can be tested separately.
print('suffix, kernel pairing',[(words[i][-4:],int(x)) for i,x in enumerate(k@H%3) if x])
assert all(rank(np.vstack([F,row]))==27 for row in np.eye(81,dtype=int))
assert rank((F+H)%3)==27
assert rank(np.hstack([F,F[[int(mirror(w[:3]),3) for w in words[::81]]]]))==27
# Keep the four suffixes fixed and move the two mirror-related rows.
def raises(p):
    return bool(k[int(p,3)] or k[int(mirror(p),3)])
pairs=[w[:3] for w in words[::81] if w[:3]<mirror(w[:3])]
for controls in (pairs,[p for p in pairs if '0' not in p]):
    print('restoring pairs',sum(map(raises,controls)),len(controls))
# Can the actual failure bit be read from the scalar?
print('failed scalar values',[int(F.flat[int(w,3)]) for w in sorted(failed)])
for w in failed:
    assert any(F.flat[int(v,3)]==F.flat[int(w,3)] for v in words if v not in failed)
