from pref import *
from contextlib import redirect_stdout
import io
from forecast import first,language
with redirect_stdout(io.StringIO()):F=first(language())
here=Path(__file__).resolve().parent
t={}
for line in Path(sys.argv[1]).read_text().splitlines():
    w,*vals=line.split()
    assert w not in t
    t[w]=tuple(map(int,vals))
for line in (here/'frozen21.txt').read_text().splitlines():
    w,*vals=line.split()
    d,j,J,m,M,g=map(int,vals)
    assert not any(w[:i] in F for i in range(3,14))
    for i in range(14,21):
        u=w[:i]
        p,q=t[u][2:]
        P,Q=t[neg(u)][2:]
        assert (p==q and P==Q) or (p,q)==(Q,P)
    a=w[-5]
    depth=d*(12 if '0' in w[-5:] else 18)
    for z,s,k in [(w,a,m),(neg(w),neg(a),M)]:
        assert t[z]==(depth,2*depth,*((k,2*depth) if s=='1' else (2*depth,k)))
    assert M-m==g!=0
    print(w,m,M,g)
