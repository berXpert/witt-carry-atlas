"""Run with PYTHONPATH=k9:k8:k7:k5 from the contact-class directory."""
import json
from functools import lru_cache
from pathlib import Path
from contact import Acols,Bcols,decode

columns=(36,1,25,13,21,9,73,7,78,6,3,75,66,66,9,21,78,57,42,36,44,64,28)


def measure(A,B):
    x=int(A[162])
    r=[-int(B[324])%3]
    for i in range(1,5):
        y=x**i*int(B[405-81//3**i])
        r.append((y-sum(x**(j+1)*int(A[243-81//3**j])*r[i-j]
                        for j in range(1,i+1)))%3)
    v=[int(A[i]) for i in Acols]+[int(B[i]) for i in Bcols]
    f=[sum(c//3**j%3*a for c,a in zip(columns,v))%3 for j in range(4)]
    return ''.join(map(str,(x,*r,*f)))


@lru_cache(None)
def table():
    return json.loads(Path(__file__).with_name('table.json').read_text())


def save(A,B):
    return table()[measure(A,B)]
