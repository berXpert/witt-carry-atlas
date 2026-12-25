"""Check every zero-sign block choice through two returns on both orientations."""
from pathlib import Path
from runpy import run_path
S=run_path(str(Path(__file__).with_name('check.py')))
F=S['F']
neg=F['neg']
for n,d in [(7,54),(9,162)]:
    roots=[w for w in S['seeds'] if len(w)==n]
    base=F['edges'](roots+[neg(w) for w in roots],4*d)
    previous=base
    for i in (1,2):
        words=[w+'0'+x for w in previous for x in '12']
        current=F['edges'](words,4*d*2**i)
        keep=0
        for w in words:
            old=previous[w[:-2]]
            fast='1' if old[0]<old[1] else '2'
            D=d*2**(i-1)
            m=max(old)+4*D if w[-1]==fast else 6*D
            expected=(m,4*D) if w[-1]=='1' else (4*D,m)
            assert current[w]==expected
            if w[0]=='1' and max(current[w])!=max(current[neg(w)]):
                keep+=1
                assert max(current[neg(w)])-m==max(base[neg(w[:n])])-max(base[w[:n]])
        print(n,i,len(words)//2,keep,flush=True)
        assert keep==len(roots)
        previous=current
