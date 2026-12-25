from pathlib import Path
import sys
base=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(base/'predict'))
from candidates import neg,load,bound
roots=['1221111121122','1221111221122','1222022011121','1222022022212','1221122212121','1221112121122']
if __name__=='__main__':
    t=load(sys.argv[1],13)
    prior={s.split()[0] for s in (base/'predict/results.txt').read_text().splitlines() if s.startswith('122')}
    for w in roots:
        assert not any(w.startswith(z) for z in prior)
        for v in (w,neg(w)):
            d,e,*_=t[v]
            assert d==t[w][0] and e>=2*d and all(bound(t,v,i)>=m*d for i,m in enumerate((6,9,18))),v
            print(v,d)
