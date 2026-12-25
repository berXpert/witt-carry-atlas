"""Separate prior failures, tested controls, and known replacement chains."""
from collections import Counter
from pathlib import Path
import sys
from forecast import neg,groups,first,language
from contextlib import redirect_stdout
import io
here=Path(__file__).resolve().parent

def load(path):
    t={}
    for l in Path(path).read_text().splitlines():
        w,*r=l.split()
        assert w not in t
        t[w]=tuple(map(int,r))
    return t

def edited(w):
    return w[:-1]+neg(w[-1])+w[-1]+neg(w[-1])

def evaluate(path):
    t=load(path)
    with redirect_stdout(io.StringIO()):F=first(language())
    known=set((here.parent/'tree/tested.txt').read_text().splitlines()[-1].split()[1:])
    a,b,c=groups()
    assert set(t)=={s[:n] for w in a|b|c for s in (w,neg(w)) for n in range(14,18)}
    def failed(w):
        d,e,p,q=t[w]
        D,E,P,Q=t[neg(w)]
        return (p!=q or P!=Q) and (p,q)!=(Q,P)
    def onset(w):
        return all(w[:k] not in F for k in range(1,14)) and not any(failed(w[:n]) for n in range(14,17))
    hits={w for w in a|b|c if onset(w) and failed(w)}
    edits={edited(w) for w in known}
    for w in sorted(a|b|c):
        d,e,p,q=t[w]
        D,E,P,Q=t[neg(w)]
        print(w,'AB' if w in a&b else 'A' if w in a else 'B' if w in b else 'control',
              'first' if w in hits else 'earlier' if not onset(w) else 'negative',
              'edit' if w in edits else '-',d,D,p,q,P,Q)
    for label,g in [('A',a),('B',b),('both',a&b),('onlyA',a-b),('onlyB',b-a),('union',a|b),('controls',c)]:
        print(label,len(g),'first',len(g&hits),'known edits',len(g&hits&edits),'other',len((g&hits)-edits))
    print('signed gaps',sorted(Counter(max(t[neg(w)][2:])-max(t[w][2:]) for w in hits).items()))
    print('gaps through 13',sorted({abs(max(map(int,l.split()[4:6]))-max(map(int,l.split()[6:8]))) for l in (here.parent/'predict/results.txt').read_text().splitlines() if not l.startswith('summary')}))
if __name__=='__main__':evaluate(sys.argv[1])
