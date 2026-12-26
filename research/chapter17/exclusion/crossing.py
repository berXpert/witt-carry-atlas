"""Check the no-overlap assumption and old distances on all 68 stems."""
from pathlib import Path
from collections import Counter
import sys
chapter=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(chapter/'stems'))
from rule import select,derive,power,add,seeds,identity

derive.K=26865
hist=Counter()
accepted=set()
for w,A,B in seeds(Path(sys.argv[1]),12):
    if not select(w): continue
    Z=add(2592,(1,B),(-2,power(A,2,2592)))
    D=derive.evaluate(identity(2,1),A,Z,648,(1944,2592))
    assert min(D)>26244
    n=sum(k<=26855 for k in D)
    hist[n]+=1
    if n<=2:
        assert sorted(D)==[26784,26838,26856,26865]
        accepted.add(w)
assert sum(hist.values())==68
assert accepted=={'210221121122','210222121122'}
print('old changes through 26855',sorted(hist.items()))
print('through 80567',sorted(accepted))
