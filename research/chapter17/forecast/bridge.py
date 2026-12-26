"""Compare two signed differences over all residue-two twelve-digit stems."""
from pathlib import Path
import sys
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'fourth'))
import derive
from check import add,beta,cube,formal,identity,power,seeds,sum_terms

derive.K=80595
# At length 14 one weight is 486 degrees. Weight 166 starts at 80676.
# Pull the new suffix back through the inserted pair 11.
new=sum_terms(165,(1,formal(1,'211211')),(-1,formal(1,'221121')))
old=cube(identity(2,1))
counts=Counter()
for w,A,B in seeds(Path(sys.argv[1]),12):
    if beta(w)!=2: continue
    assert beta(w+'11')==1
    P=derive.pullback(w+'11',new,648)
    R=sum_terms(497,(1,P),(1,old))
    assert R=={(0,54):2,(63,27):1,(90,15):2,(117,3):2,(95,13):1,(104,9):1,(122,1):2}
    Z=add(2592,(1,B),(-2,power(A,2,2592)))
    residual=derive.evaluate(R,A,Z,648,(1944,2592))
    counts[tuple(sorted(residual.items()))]+=1
    if w in ('210221121122','210222121122'):
        assert residual=={78732:2}
        print(w,sorted(derive.evaluate(P,A,Z,648,(1944,2592)).items()))
print('stems, residuals, pure shift',sum(counts.values()),len(counts),counts[((78732,2),)])

# Cross-check the fifth change from fresh length-fourteen ghost rows.
from predict import extend
targets={'21022112112211','21022212112211'}
verified=set()
for w,A,B in seeds(Path(sys.argv[2]),14):
    if w not in targets: continue
    rows={x[-6:]:r for x,f,r in extend(w,A,B,1944,3888,20)
          if x[-6:] in ('211211','221121')}
    changes=[(k,(a-b)%3) for k,(a,b) in enumerate(zip(rows['211211'],rows['221121']))
             if a!=b and k<=80595]
    assert changes==[(78732,2),(80352,1),(80514,2),(80568,2),(80595,2)]
    verified.add(w)
assert verified==targets
print('fifth verified from both fourteen-digit seeds')
