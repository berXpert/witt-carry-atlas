"""Replay the two original DFA tables, no length-15 refit."""
from pathlib import Path
from contextlib import redirect_stdout
import sys,io
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'language'))
from cover import fit,first,language
def neg(w):return w.translate(str.maketrans('12','21'))
def alerts(last,n):
    with redirect_stdout(io.StringIO()):F=first(language())
    size,hits,raw=fit(F,13,last)
    t=[list(map(int,l.split()[:5])) for l in raw.splitlines()[1:]]
    assert size==len(t)==32
    todo=[(0,'122')]
    for k in range(3,n):
        todo=[(t[i][j],w+c) for i,w in todo for j,c in enumerate('012',2)
              if t[i][1:]!=[0,i,i,i]]
        if k==14:assert {w for i,w in todo if t[i][1]}==hits
    return {w for i,w in todo if t[i][1]}
def groups():
    a,b=[alerts(last,17) for last in (False,True)]
    vs=a|b
    controls={w[:-1]+neg(w[-1]) for w in vs}-vs
    return a,b,controls
if __name__=='__main__':
    a,b,c=groups()
    for w in sorted(a|b|c):print(w,'AB' if w in a&b else 'A' if w in a else 'B' if w in b else 'control')
