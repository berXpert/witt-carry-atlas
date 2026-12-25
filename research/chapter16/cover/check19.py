from score import load,here
from forecast import neg,first,language
import sys
from contextlib import redirect_stdout
import io
t=load(sys.argv[1])
with redirect_stdout(io.StringIO()):F=first(language())
for l in (here/'extra19.txt').read_text().splitlines():
    w=l.split()[0]
    fail=[]
    for i in range(1,20):
        u=w[:i]
        if i<=13:
            if u in F:fail.append(i)
            continue
        d,e,p,q=t[u]
        D,E,P,Q=t[neg(u)]
        if (p!=q or P!=Q) and (p,q)!=(Q,P):fail.append(i)
    print(w,d,D,max(p,q),max(P,Q),max(P,Q)-max(p,q),fail)
